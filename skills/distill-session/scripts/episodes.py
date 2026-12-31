"""Collect timestamped skill use without printing transcript text."""
import argparse
import ast
import errno
import glob
import hashlib
import json
import math
import os
import re
import shlex
import socket
import sqlite3
import stat
import subprocess
import sys
import time
import warnings
from bisect import bisect_right
from contextlib import closing, contextmanager
from datetime import datetime
from itertools import groupby, islice
from pathlib import Path
from urllib.parse import unquote

HOME = os.path.expanduser("~")
STORES = {
    "claude": [".claude/projects/*/*.jsonl", ".claude/projects/*/*/subagents/**/*.jsonl", ".claude/history.jsonl"],
    "codex": [f".codex/{base}/*.jsonl{suffix}" for base in ("sessions/*/*/*", "archived_sessions") for suffix in ("", ".zst")],
    "grok": [".grok/sessions/*/*/chat_history.jsonl"],
    "antigravity": [".gemini/antigravity*/brain/*/.system_generated/logs/transcript_full.jsonl"],
    "devin": [".local/share/devin/cli/sessions.db"],
    "opencode": [".local/share/opencode/opencode.db"],
}


def timestamp(row):
    for key in ("timestamp", "ts", "created_at"):
        value = row.get(key)
        try:
            if isinstance(value, (int, float)):
                return value / 1000 if value > 1e12 else value
            if isinstance(value, str):
                value = re.sub(r"\.(\d+)", lambda m: "." + m[1][:6].ljust(6, "0"), value)
                return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()
        except (ValueError, OverflowError, OSError):
            continue


@contextmanager
def transcript(path):
    if path.suffix != ".zst":
        with path.open("rb") as stream:
            yield stream
        return
    try:
        from compression import zstd
    except ImportError:
        with subprocess.Popen(["zstd", "-dcq", "--", str(path)], stdout=subprocess.PIPE) as decoder:
            with decoder.stdout:
                yield decoder.stdout
            if decoder.wait() and decoder.returncode != -13:
                raise OSError("Could not decompress archive")
    else:
        try:
            with zstd.open(path, "rb") as stream:
                yield stream
        except (zstd.ZstdError, EOFError) as error:
            raise OSError("Could not decompress archive") from error


def rows(path, cutoff=None):
    with transcript(path) as stream:
        # Claude appends turns chronologically. A touched archive can be gigabytes long.
        if cutoff is not None and stream.seek(0, 2) > 65536:
            stream.seek(-65536, 2)
            for line in reversed(stream.readlines()[1:]):
                try:
                    row = json.loads(line)
                except (ValueError, RecursionError):
                    continue
                stamp = timestamp(row) if isinstance(row, dict) else None
                if stamp is not None:
                    if stamp < cutoff:
                        return
                    break
        if cutoff is not None:
            stream.seek(0)
        for number, line in enumerate(stream, 1):
            if b'"response_item"' in line[:180] and b'"type":"reasoning"' in line[:300]:
                continue
            try:
                row = json.loads(line)
            except (ValueError, RecursionError):
                continue
            if isinstance(row, dict):
                yield number, row


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, dict):
        return text_of(content.get("text") or content.get("content") or content.get("output") or content.get("value"))
    if isinstance(content, list):
        return "\n".join(text_of(item) for item in content if isinstance(item, str)
                         or isinstance(item, dict) and item.get("type") not in ("reasoning", "thinking", "redacted_thinking"))
    return ""


def shell_paths(command, cwd=""):
    if isinstance(command, list):
        if not all(isinstance(token, str) for token in command):
            return
        command = command[-1] if len(command) >= 3 and command[-2] in ("-c", "-lc") else shlex.join(command)
    if not isinstance(command, str) or "SKILL.md" not in command:
        return
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|<>\n")
    lexer.whitespace_split = True
    lexer.whitespace = " \t\r"
    words = []
    try:
        for token in lexer:
            if token.strip(";&|<>\n"):
                words.append(token)
            else:
                if len(words) == 2 and words[0] == "cd":
                    cwd = resolve_path(words[1], cwd)
                for operand in read_operands(words):
                    yield resolve_path(operand, cwd)
                words = []
        for operand in read_operands(words):
            yield resolve_path(operand, cwd)
    except ValueError:
        return


def read_operands(words):
    if not words:
        return
    program = os.path.basename(words[0])
    if program in ("bash", "sh", "zsh") and len(words) >= 3 and words[1] in ("-c", "-lc"):
        yield from shell_paths(words[2])
    elif program in ("cat", "head", "tail", "nl", "less", "bat", "sed", "more"):
        for word in words[1:]:
            if not word.startswith("-") and "SKILL.md" in word:
                yield word
    elif program in ("python", "python3") and words[1:2] == ["-c"] and len(words) > 2:
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", SyntaxWarning)
                tree = ast.parse(words[2])
        except (SyntaxError, ValueError):
            return
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open" and node.args:
                if isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
                    yield node.args[0].value


def expand_paths(path, depth=0):
    if depth > 8:
        return
    match = re.search(r"\{([^{}]*,[^{}]*)\}", path)
    if not match:
        yield path
    else:
        for choice in match[1].split(","):
            yield from expand_paths(path[:match.start()] + choice + path[match.end():], depth + 1)


def resolve_path(path, base):
    path = re.sub(r"^(?:~|\$HOME|\$\{HOME\})/", lambda _: HOME + "/", path)
    if isinstance(base, str) and os.path.isabs(base):
        path = os.path.join(base, path)
    return os.path.normpath(path)


def exec_paths(source, cwd):
    if not isinstance(source, str) or "SKILL.md" not in source:
        return
    mapped = re.search(r"""\b(?:cat|head|sed|tail)\s+[^;\n]*?(?:["']\s*\+|\$\{)""", source)
    # Codex records the outer JavaScript call. Read its string literals without running them.
    for match in re.finditer(r"""([\x60"'])(?:\\.|(?!\1)[^\\])*\1""", source, re.S):
        literal = match[0][1:-1]
        if "SKILL.md" in literal:
            if mapped and re.fullmatch(r"[^\s;]+/SKILL\.md", literal):
                yield resolve_path(literal, cwd)
                continue
            command = re.sub(r"""\\([\x60"'\\])""", r"\1", literal)
            yield from shell_paths(command, cwd)
            for loop in re.finditer(r"\bfor (\w+) in ([\w -]+);\s*do\s+(.+?)(?:;\s*done\b|$)", command, re.S):
                variable, values, body = loop.groups()
                if "SKILL.md" not in body:
                    continue
                assignment = re.match(r"""(\w+)=["']?([^\s"']+/SKILL\.md)["']?;""", body)
                if assignment:
                    body = body[assignment.end():].replace("$" + assignment[1], assignment[2])
                for name in values.split():
                    yield from shell_paths(body.replace("$" + variable, name), cwd)


def targets(call, skills, cwd):
    tool = str(call.get("name", "")).lower()
    args = call.get("arguments", call.get("args", call.get("input", call.get("action", {}))))
    if isinstance(args, str):
        try:
            args = json.loads(args)
        except (ValueError, RecursionError):
            args = {"cmd": args}
    if not isinstance(args, dict):
        return
    if tool in ("skill", "use_skill", "load_skill"):
        name = str(args.get("skill") or args.get("name")).split(":")[-1]
        if name in skills:
            yield name, "skill", None
        return
    base = args.get("workdir") or args.get("cwd") or cwd
    if tool in ("read", "read_file", "view_file", "readfile", "read_files"):
        paths = [args[k] for k in ("file_path", "target_file", "path", "Path", "AbsolutePath", "filePath") if k in args]
        if isinstance(args.get("paths"), list):
            paths.extend(args["paths"])
    elif tool == "exec" and call.get("type") == "custom_tool_call":
        command = args.get("cmd")
        paths = list(exec_paths(command, base)) or shell_paths(command, base)
    elif tool in ("exec", "bash", "shell", "shell_command", "exec_command", "local_shell_call",
                  "run_terminal_command", "run_command", "terminal"):
        paths = shell_paths(args.get("cmd") or args.get("command") or args.get("CommandLine"), base)
    else:
        return
    for raw in paths:
        if not isinstance(raw, str):
            continue
        for path in islice(expand_paths(raw.strip("'\"")), 512):
            path = resolve_path(path, base)
            if os.path.basename(path) == "SKILL.md" and Path(path).parent.name in skills:
                yield Path(path).parent.name, "read", path


def failed(row, text):
    return (row.get("is_error") or row.get("error") or row.get("status") in ("FAILED", "ERROR", "failed")
            or row.get("exit_code") not in (None, 0, "0")
            or re.search(r"(?im)^(?:error[: ]|<tool_use_error>|.*?: (?:no such file|permission denied)|(?:process exited with code|exit code:?)\s*[^0\s])", text))


def record_result(group, result, number):
    output = result.get("output", result.get("content"))
    if isinstance(output, str) and output.startswith(("{", "[")):
        try:
            output = json.loads(output)
        except (ValueError, RecursionError):
            pass
    parts = output if isinstance(output, list) else [output]
    texts = []
    for part in parts:
        value = text_of(part)
        if value.startswith("{") and '"output"' in value:
            try:
                value = text_of(json.loads(value)) or value
            except (ValueError, RecursionError):
                pass
        texts.append(value)
    text = "\n".join(texts).replace("\\n", "\n")
    names = set(re.findall(r"""(?m)^[ \t]*(?:\d+[ \t]*(?:[:→|]|\t)[ \t]*)?name:[ \t]*["']?([\w-]+)["']?[ \t]*\r?$""", text))
    error = result.get("type") == "ERROR_MESSAGE" or failed(result, text)
    if isinstance(output, dict):
        metadata = output.get("metadata")
        error = error or failed(output, text) or (isinstance(metadata, dict) and failed(metadata, ""))
    for item in group:
        item["result_line"] = number
        skill = item["skill"]
        header = re.search(rf'---\s*\nname: {re.escape(skill)}\s*\ndescription:', text)
        target = item["path"]
        path_error = target and re.search(rf'(?im)(?:^|[\s"\x27]){re.escape(target)}: (?:no such file|permission denied)', text)
        if item["status"] == "failed" or path_error or (error and not header and len(group) == 1):
            item["status"] = "failed"
            reason = (path_error[0] if path_error else text).lower()
            item["failure"] = ("denied" if "permission denied" in reason else
                               "missing" if "no such file" in reason else "error")
        elif skill in names:
            item["status"] = "loaded"


def grok_events(path, exclude):
    events = {}
    mode = "parent"
    if path.exists():
        for number, event in rows(path):
            if exclude and exclude in str(event.get("session_id", "")):
                return {}, None
            if event.get("session_relationship") in ("subagent", "child"):
                mode = "subagent"
            if event.get("type") == "turn_started":
                events.setdefault("turns", []).append(timestamp(event))
            if event.get("type") == "tool_completed" and event.get("tool_call_id"):
                events[event["tool_call_id"]] = (timestamp(event), event.get("outcome"), number)
    return events, mode


def report_undated(location, missing, gaps):
    if not missing or gaps is None:
        return
    count = len(missing)
    warning = f"{location}:{min(missing)}: {count} missing timestamp{'s' if count != 1 else ''}, excluded from window"
    gaps.append(warning)
    print(warning, file=sys.stderr)


def request_text(content):
    text = text_of(content).strip()
    if text.startswith("Gode workspace session in project"):
        text = text.partition("\n")[2].strip()
    if text.startswith("<gode-session-context>") and "</gode-session-context>" in text:
        text = text.partition("</gode-session-context>")[2].strip()
    if text.startswith("<gode-message "):
        message, end, tail = text.partition("</gode-message>")
        if end and re.match(r"""<gode-message\b[^>]*\sfrom=["']Gode["'][^>]*>\s*Background job results\b""", message):
            tail = tail.strip()
            return re.sub(r"^Continue the original task within its permissions [^\n]*? Do not reply to Gode\.", "", tail).strip()
    return text


def collect(path, harness, skills, cutoff, exclude, host, until, requests=None, source=None, session=None, gaps=None,
            source_roots=()):
    missing = set()
    mode = "subagent" if "subagents" in path.parts else "parent"
    rollout = path.name.removesuffix(".zst")
    cwd = ""
    events = {}
    if harness == "grok":
        cwd = unquote(path.parent.parent.name)
        events, mode = grok_events(path.with_name("events.jsonl"), exclude)
        if not mode:
            return []
    calls, users, reports, pending = [], [], [], {}
    turn_times = iter(events.pop("turns", []))
    asks = {}
    fallback_users, fallback_reports = [], []
    anonymous = []
    if source is None:
        source = rows(path, cutoff if harness == "claude" else None)
    for number, row in source:
        stamp = timestamp(row)
        kind = row.get("type")
        data = row.get("payload") if harness == "codex" else row
        if not isinstance(data, dict):
            continue
        if kind == "session_meta":
            rollout = data.get("id") or data.get("session_id") or rollout
            origin = data.get("source")
            if isinstance(origin, dict) and "subagent" in origin:
                mode = "subagent"
            elif origin == "exec" or data.get("originator") in ("codex_exec", "codex-exec"):
                mode = "exec"
            if exclude and exclude in str(data.get("source", "")):
                return []
        if row.get("isSidechain") or data.get("source") == "subagent":
            mode = "subagent"
        ids = ("sessionId", "session_id", "parent_session_id")
        if kind == "session_meta":
            ids += ("id",)
        if exclude and any(exclude in str(data.get(k, "")) for k in ids):
            return []
        if isinstance(data.get("cwd"), str):
            cwd = data["cwd"]
        if data.get("is_eval") or data.get("source") == "eval" or re.search(r"(?:^|/)(?:plugin-evals?|claude-evals?|evals?)(?:/|$)", cwd):
            return []
        if stamp is not None and stamp >= until:
            continue
        if kind == "event_msg":
            if data.get("type") == "user_message":
                text = request_text(data.get("message", ""))
                if text:
                    fallback_users.append(number)
                    if requests is not None:
                        asks[number] = (stamp, text, None)
            elif data.get("type") == "agent_message" and data.get("phase") != "commentary":
                fallback_reports.append(number)
            continue
        message = row.get("message") if harness == "claude" else data
        if not isinstance(message, dict):
            continue
        role = message.get("role") or data.get("type")
        content = message.get("content")
        blocks = [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
        tools, results = [], []
        if role in ("USER_INPUT", "PLANNER_RESPONSE"):
            anonymous.clear()
        if role in ("user", "USER_INPUT"):
            results = [b for b in blocks if b.get("type") == "tool_result"]
            if not results:
                text = text_of(content).strip()
                if harness == "grok":
                    if row.get("synthetic_reason") or ("prompt_index" not in row and text.startswith("<")):
                        continue
                    turn_time = next(turn_times, None)
                    stamp = stamp or turn_time
                    if stamp is not None and stamp >= until:
                        continue
                    text = text.removeprefix("<user_query>").removesuffix("</user_query>").strip()
                if harness == "antigravity":
                    text = text.partition("</USER_REQUEST>")[0].removeprefix("<USER_REQUEST>").strip()
                    if text.startswith("Content of gode://session-context:"):
                        text = text.rsplit("\n…\n", 1)[-1].strip()
                text = request_text(text)
                if not users and re.match(r"(?i)^(?:devin-role|grok-role|codex-role):\s+\w+.*[|·]", text):
                    mode = "exec"
                directory = re.search(r"(?m)^Base directory for this skill: ([^\r\n]+)", text) if row.get("isMeta") else None
                if directory and harness == "claude":
                    folder = Path(directory[1].strip())
                    for item in reversed(calls):
                        if users and item["line"] < users[-1]:
                            break
                        if item["skill"] == folder.name and item["kind"] in ("skill", "command"):
                            if item["status"] != "failed":
                                item.update(status="loaded", path=str(folder / "SKILL.md"), injection_line=number)
                            break
                elif text and not row.get("isMeta") and not row.get("synthetic_reason") and not text.startswith(("<system-reminder", "# AGENTS.md instructions", "<environment_context>", "<task-notification", "<subagent_notification", "<turn_aborted", "<local-command", "<skill>", "This session is being continued")):
                    users.append(number)
                    if requests is not None:
                        asks[number] = (stamp, text, row.get("uuid"))
                    command = re.match(r"(?:<command-message>[^<]+</command-message>\s*)?(?:<command-name>/?([\w:-]+)</command-name>|[/$]([\w:-]+)(?=\s|$))", text)
                    if command:
                        name = (command[1] or command[2]).split(":")[-1]
                        if name in skills and stamp is None:
                            missing.add(number)
                        elif name in skills and cutoff <= stamp < until:
                            calls.append(dict(line=number, skill=name, kind="command", path=None, timestamp=stamp,
                                              status="explicit", event_id=row.get("uuid")))
        elif role in ("assistant", "PLANNER_RESPONSE"):
            tools = [b for b in blocks if b.get("type") == "tool_use"] + (message.get("tool_calls") or [])
            if not tools and text_of(content).strip() and message.get("phase") != "commentary":
                reports.append(number)
        elif role in ("function_call", "custom_tool_call", "local_shell_call"):
            tools = [data]
        elif role in ("function_call_output", "custom_tool_call_output", "local_shell_call_output", "tool_result", "tool", "GENERIC", "ERROR_MESSAGE"):
            results = [data]

        for tool in tools:
            if not isinstance(tool, dict):
                continue
            key = tool.get("call_id") or tool.get("id") or tool.get("tool_call_id")
            when, outcome, event_line = events.get(key, (None, None, None))
            when = when if when is not None else stamp
            group = []
            if when is None or cutoff <= when < until:
                for name, action, target in dict.fromkeys(targets({"name": role, **tool}, skills, cwd)):
                    if when is None:
                        missing.add(number)
                        continue
                    item = dict(line=number, skill=name, kind=action, path=target, timestamp=when, event_id=key or row.get("uuid"),
                                status="failed" if outcome in ("error", "failed", "cancelled") else "unconfirmed")
                    if target and os.path.dirname(os.path.dirname(target)) in source_roots:
                        item["source_read"] = True
                    if event_line:
                        item["event_line"] = event_line
                    calls.append(item)
                    group.append(item)
            if harness == "antigravity":
                anonymous.append(group)
            elif key and group:
                pending[key] = group
        for result in results:
            key = result.get("call_id") or result.get("tool_use_id") or result.get("tool_call_id")
            group = anonymous.pop(0) if anonymous else pending.pop(key, [])
            if group:
                record_result(group, result, number)

    users = users or fallback_users
    reports = reports or fallback_reports
    location = str(path) if session is None else f"{path}#{session}"
    identity = rollout if harness == "codex" else location
    project = cwd or (path.parent.name if harness == "claude" else "")
    by_ask = {}
    size = path.stat().st_size if calls else 0
    for item in calls:
        n = item["line"]
        at = bisect_right(users, n)
        ask = users[at - 1] if at else None
        following = users[at:at + 3]
        final = last_report(reports, n, following)
        item.update(host=host, harness=harness, file=location, session=identity, size=size, mode=mode,
                    project=project, ask=ask, final=final, next=following)
        if not item.get("source_read"):
            by_ask.setdefault(ask, []).append(item)
    if requests is not None and mode == "parent":
        for at, n in enumerate(users):
            stamp, text, event_id = asks[n]
            if stamp is None:
                missing.add(n)
                continue
            if not cutoff <= stamp < until or not isinstance(text, str):
                continue
            following = users[at + 1:at + 4]
            group = by_ask.get(n, [])
            requests.append(dict(host=host, harness=harness, file=location, session=identity, project=project, line=n, timestamp=stamp,
                                 skills=sorted({r["skill"] for r in group if r["status"] in ("explicit", "loaded")}),
                                 attempts=sorted({r["skill"] for r in group}), final=last_report(reports, n, following),
                                 next=following, text=text, event_id=event_id))
    report_undated(location, missing, gaps)
    return calls


def last_report(reports, number, following):
    i = bisect_right(reports, following[0]) if following else len(reports)
    return reports[i - 1] if i and reports[i - 1] > number else None


def database_rows(db, harness):
    tables = {name for name, in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if harness == "devin":
        query = """SELECT n.session_id, s.working_directory, n.row_id, n.created_at, n.chat_message
                   FROM message_nodes n JOIN sessions s ON s.id=n.session_id ORDER BY n.session_id,n.row_id"""
        for sid, cwd, n, t, raw in db.execute(query):
            data = decoded(raw)
            role = data.get("role")
            if role not in ("user", "assistant", "tool"):
                continue
            if role == "user" and (data.get("metadata") or {}).get("is_user_input") is False:
                continue
            yield sid, n, dict(type=role, timestamp=t, cwd=cwd, content=data.get("content"),
                               tool_calls=data.get("tool_calls"), tool_call_id=data.get("tool_call_id"))
        return

    if not ({"session_v2", "session_message"} <= tables or {"session", "message", "part"} <= tables):
        raise sqlite3.DatabaseError("Unsupported session layout")
    if {"session_v2", "session_message"} <= tables:
        query = """SELECT m.session_id,s.directory,s.parent_id,m.seq,m.time_created,m.type,m.data
                   FROM session_message m JOIN session_v2 s ON s.id=m.session_id ORDER BY m.session_id,m.seq"""
        for sid, cwd, parent, n, t, role, raw in db.execute(query):
            data = decoded(raw)
            parts = data.get("content") or []
            if isinstance(parts, str):
                parts = [dict(type="text", text=parts)]
            if not parts and "session_part" in tables:
                parts = [decoded(x) for x, in db.execute(
                    "SELECT p.data FROM session_part p JOIN session_message m ON m.id=p.message_id "
                    "WHERE m.session_id=? AND m.seq=? ORDER BY p.ordinal", (sid, n))]
            yield from opencode_rows(sid, cwd, parent, n, t, role, parts, data.get("text"))
    if {"session", "message", "part"} <= tables:
        query = """SELECT m.session_id,s.directory,s.parent_id,m.rowid,m.time_created,m.data,p.data
                   FROM message m JOIN session s ON s.id=m.session_id LEFT JOIN part p ON p.message_id=m.id
                   ORDER BY m.session_id,m.rowid,p.time_created,p.id"""
        for _, group in groupby(db.execute(query), key=lambda r: (r[0], r[3])):
            first = next(group)
            sid, cwd, parent, n, t, raw, part = first
            parts = [decoded(part)] + [decoded(r[6]) for r in group]
            yield from opencode_rows(sid, cwd, parent, n, t, decoded(raw).get("role"), parts, None)


def decoded(raw):
    try:
        value = json.loads(raw)
        return value if isinstance(value, dict) else {}
    except (ValueError, TypeError, RecursionError):
        return {}


def opencode_rows(sid, cwd, parent, n, t, role, parts, text):
    if role not in ("user", "assistant"):
        return
    tools, results, messages = [], [], []
    for part in parts:
        if not isinstance(part, dict) or part.get("synthetic"):
            continue
        if part.get("type") == "text":
            messages.append(part)
        if part.get("type") == "tool" and role == "assistant":
            state = part.get("state") or {}
            key = part.get("callID") or part.get("id")
            tools.append(dict(name=part.get("name") or part.get("tool"), arguments=state.get("input"), id=key))
            if state.get("status") in ("completed", "error", "failed"):
                results.append(dict(type="tool_result", tool_call_id=key, is_error=state["status"] != "completed",
                                    output=state.get("output", state.get("content"))))
    yield sid, n, dict(type=role, timestamp=t, cwd=cwd, parent_session_id=parent,
                       source="subagent" if parent else "parent", content=text or messages, tool_calls=tools)
    for result in results:
        yield sid, n, result


def episodes(skills, days, exclude, until=None, requests=None, gaps=None, source_roots=()):
    host = socket.gethostname().split(".")[0]
    until = time.time() if until is None else until
    cutoff = until - days * 86400
    found = []
    transcripts = set()
    source_roots = {os.path.abspath(os.path.expanduser(root)) for root in source_roots}
    for harness, patterns in STORES.items():
        for pattern in patterns:
            for path in Path(HOME).glob(pattern):
                if harness == "claude" and path.name != "history.jsonl":
                    transcripts.add(path.stem)
                if (exclude and exclude in str(path)) or re.search(r"(^|[/_-])(?:evals?|plugin-eval)(?:[/_.-]|$)", str(path.relative_to(HOME))):
                    continue
                try:
                    if path.name == "history.jsonl":
                        if requests is None:
                            continue
                        missing = set()
                        for n, event in rows(path):
                            sid = event.get("sessionId")
                            t = timestamp(event)
                            text = request_text(event.get("display"))
                            if (not isinstance(sid, str) or not sid or sid in transcripts or (exclude and exclude in sid)
                                    or not isinstance(text, str) or not text.strip()):
                                continue
                            if t is None:
                                missing.add(n)
                                continue
                            if not cutoff <= t < until:
                                continue
                            requests.append(dict(host=host, harness=harness, file=str(path), session=sid,
                                                 project=event.get("project") or "", line=n, timestamp=t, history_only=True,
                                                 skills=[], attempts=[], final=None, next=[], text=text))
                        report_undated(path, missing, gaps)
                    elif path.suffix == ".db":
                        with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True, timeout=2)) as db:
                            db.execute("PRAGMA query_only=ON")
                            db.execute("PRAGMA trusted_schema=OFF")
                            for sid, group in groupby(database_rows(db, harness), key=lambda r: r[0]):
                                if exclude and exclude in sid:
                                    continue
                                events = ((n, event) for _, n, event in group)
                                found.extend(collect(path, harness, skills, cutoff, exclude, host, until, requests,
                                                     events, sid, gaps, source_roots))
                    else:
                        found.extend(collect(path, harness, skills, cutoff, exclude, host, until, requests,
                                             gaps=gaps, source_roots=source_roots))
                except (OSError, sqlite3.Error) as error:
                    category = "database unreadable" if isinstance(error, sqlite3.Error) else "archive or file unreadable"
                    warning = f"Cannot read {path} ({category})"
                    if gaps is not None:
                        gaps.append(warning)
                    print(warning, file=sys.stderr)
    if requests is not None:
        requests[:] = reconcile_rollouts(requests)
    return sorted(reconcile_rollouts(found), key=lambda item: item["timestamp"], reverse=True)


def reconcile_rollouts(records):
    # Forks can copy a prefix at different line numbers. Prefer a copy with the result and follow-up.
    unique = {}
    for index, item in enumerate(records):
        event_id = item.pop("event_id", None)
        target = item.get("path") if item.get("kind") == "read" else None
        origin = (item["host"], item["harness"], item["timestamp"], item.get("kind"), item.get("skill"), target)
        if item["harness"] in ("claude", "codex") and isinstance(event_id, str) and event_id:
            key = (*origin, "id", event_id)
        elif item["harness"] == "codex":
            key = (*origin, "line", item["session"], item["line"], item.get("text"))
        else:
            key = index
        prior = unique.get(key)
        if prior is None or evidence(item) > evidence(prior):
            unique[key] = item
    seen = set()
    failures = {}
    for item in sorted(unique.values(), key=lambda r: (r["timestamp"], r["line"])):
        if "skill" not in item:
            continue
        item["repeated"] = False
        if item.get("source_read"):
            continue
        pair = (item["host"], item["harness"], item["session"], item["skill"])
        turn = (*pair, item["ask"])
        if item.get("status") == "loaded":
            item["repeated"] = pair in seen
            seen.add(pair)
            for failure in failures.pop(turn, []):
                failure["recovered_at"] = item["line"]
        elif item["status"] == "failed":
            item.setdefault("failure", "error")
            if item["ask"] is not None:
                failures.setdefault(turn, []).append(item)
    return list(unique.values())


def evidence(item):
    return (item.get("status") == "loaded", item.get("status") == "failed",
            len(item.get("skills", ())), len(item.get("attempts", ())),
            bool(item.get("final")), len(item["next"]), item.get("mode") == "parent")


def folder_hash(folder):
    digest = hashlib.sha256()
    for directory, names, files in os.walk(folder):
        names[:] = sorted(n for n in names if not n.startswith(".") and n != "__pycache__")
        for name in sorted(files):
            if name.startswith(".") or name.endswith(".pyc"):
                continue
            full = os.path.join(directory, name)
            digest.update(os.path.relpath(full, folder).encode())
            digest.update(Path(full).read_bytes())
    return digest.hexdigest()[:12]


def hashes(roots):
    result = {}
    for root in roots:
        for skill in sorted(glob.glob(os.path.join(os.path.expanduser(root), "*", "SKILL.md"))):
            folder = os.path.dirname(skill)
            result[os.path.join(root, os.path.basename(folder))] = folder_hash(os.path.realpath(folder))
    return result


def roots(harness):
    if harness == "antigravity":
        return [Path(HOME, ".gemini/config/skills"), *sorted(Path(HOME, ".gemini").glob("antigravity*/skills"))]
    return [Path(HOME, "." + harness, "skills")]


def installation(path):
    entry = dict(path=str(path), realpath=None)
    try:
        if not stat.S_ISREG(path.stat().st_mode):
            return dict(entry, access="invalid")
        entry["realpath"] = str(path.resolve(strict=True))
        with path.open("rb") as stream:
            lines = stream.read(20480).splitlines()
        end = lines.index(b"---", 1) if lines and lines[0] == b"---" else 0
        names = [line[5:].strip().strip(b"\"'") for line in lines[1:end] if line.startswith(b"name:")]
        access = "readable" if names == [path.parent.name.encode()] else "invalid"
    except PermissionError:
        access = "denied"
    except FileNotFoundError:
        dangling = any(p.is_symlink() and not p.exists() for p in (path, path.parent, path.parent.parent))
        access = "broken" if dangling else "missing"
    except ValueError:
        access = "invalid"
    except OSError as error:
        access = "broken" if error.errno == errno.ELOOP else "unreadable"
    except RuntimeError:
        access = "broken"
    return dict(entry, access=access)


def installations(skills):
    shared = {name: installation(Path(HOME, ".agents/skills", name, "SKILL.md")) for name in sorted(skills)}
    result = {}
    for harness in STORES:
        explicit = roots(harness)
        result[harness] = {name: dict(shared=entry, explicit=[installation(root / name / "SKILL.md") for root in explicit])
                           for name, entry in shared.items()}
    return result


def inventory(skills, records):
    result = installations(skills)
    groups = {}
    for record in records:
        groups.setdefault((record["harness"], record["skill"]), []).append(record)
    for harness, entries in result.items():
        for name, entry in entries.items():
            group = groups.get((harness, name), [])
            matches = [r for r in group if not r.get("source_read")]
            loads = [r for r in matches if r["status"] == "loaded"]
            sessions = {r["session"]: r["mode"] for r in matches
                        if r["status"] == "loaded" or (r["kind"] in ("command", "skill") and r["status"] != "failed")}
            actual = [dict(path=p, realpath=os.path.realpath(p) if os.path.isfile(p) else None)
                      for p in sorted({r["path"] for r in loads if r["path"] and os.path.isabs(r["path"])})]
            paths = {loc["realpath"] for loc in [entry["shared"], *entry["explicit"], *actual] if loc["realpath"]}
            entry.update(
                loaded_paths=actual, path_mismatch=len(paths) > 1, source_reads=len(group) - len(matches),
                confirmed_sessions=len({r["session"] for r in loads}),
                reported_sessions=len({r["session"] for r in loads if r["final"] is not None}),
                recovered=sum("recovered_at" in r for r in matches),
                sessions=len(sessions), by_mode={mode: sum(m == mode for m in sessions.values())
                                                 for mode in ("parent", "exec", "subagent")},
                explicit_calls=sum(r["kind"] in ("command", "skill") for r in matches),
                attempts=sum(r["kind"] != "command" for r in matches),
                failed=sum(r["status"] == "failed" for r in matches),
                unconfirmed=sum(r["status"] == "unconfirmed" for r in matches),
                loads=len(loads), repeats=sum(r["repeated"] for r in loads),
                unknown_load_paths=sum(not r["path"] or not os.path.isabs(r["path"]) for r in loads))
    return result


def discovery(requests, terms):
    clusters = {}
    for request in requests:
        text = " ".join(request.pop("text").casefold().split())
        request["matches"] = [i for i, term in enumerate(terms) if term.casefold() in text]
        if text:
            digest = hashlib.sha256(text.encode("utf-8", errors="replace")).digest()
            request["group"] = clusters.setdefault(digest, len(clusters) + 1)
    return sorted(requests, key=lambda r: r["timestamp"], reverse=True)


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("hashes").add_argument("roots", nargs="*")
    for name in ("episodes", "inventory", "check-install"):
        command = commands.add_parser(name)
        command.add_argument("--skills", required=True)
        if name == "check-install":
            continue
        command.add_argument("--source-root", action="append", default=[], help="Skill source directory to separate from usage")
        command.add_argument("--days", type=float, default=7)
        command.add_argument("--until", type=float, default=time.time(), help="Exclusive Unix timestamp shared across hosts")
        command.add_argument("--exclude", default="")
        if name == "inventory":
            command.add_argument("--match", action="append", default=[], help="Label requests containing this phrase by index")
    args = parser.parse_args(argv)
    if args.command == "hashes":
        defaults = [Path(HOME, ".agents/skills")] + [root for harness in STORES for root in roots(harness)]
        result = hashes(args.roots or defaults)
    else:
        skills = {s.strip() for s in args.skills.split(",") if s.strip()}
        if not skills or any(not re.fullmatch(r"[\w-]+", s) for s in skills):
            parser.error("Expected comma-separated skill names")
        if args.command == "check-install":
            entries = installations(skills)
            json.dump(entries, sys.stdout)
            for name in skills:
                states = {loc["access"] for group in entries.values()
                          for loc in [group[name]["shared"], *group[name]["explicit"]]}
                if "readable" not in states or states - {"missing", "readable"}:
                    return 1
            return 0
        if not math.isfinite(args.days) or args.days <= 0 or not math.isfinite(args.until):
            parser.error("Expected a positive duration and a finite end timestamp")
        requests = [] if args.command == "inventory" else None
        gaps = []
        result = episodes(skills, args.days, args.exclude, args.until, requests, gaps, args.source_root)
        if args.command == "inventory":
            result = dict(until=args.until, since=args.until - args.days * 86400,
                          inventory=inventory(skills, result), episodes=result,
                          requests=discovery(requests, args.match), gaps=gaps)
    json.dump(result, sys.stdout, indent=1 if args.command == "hashes" else None)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
