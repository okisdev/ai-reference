"""Exercise distill-session's episodes.py matcher and folder hash."""
import importlib.util
import json
import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve().parent.parent / "skills/distill-session/scripts/episodes.py"
spec = importlib.util.spec_from_file_location("episodes", SCRIPT)
episodes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(episodes)


class EpisodeTests(unittest.TestCase):
    def setUp(self):
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.addCleanup(setattr, episodes, "HOME", episodes.HOME)
        episodes.HOME = home.name
        self.home = Path(home.name)
        self.now = episodes.datetime.now().astimezone().isoformat()
        self.claude = ".claude/projects/project/session.jsonl"
        self.codex = ".codex/sessions/2001/01/01/rollout-session.jsonl"
        self.grok = ".grok/sessions/%2Frepo/session/"
        self.gravity = ".gemini/antigravity-ide/brain/session/.system_generated/logs/transcript_full.jsonl"

    def write(self, filename, *rows):
        path = self.home / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(r) + "\n" for r in rows))
        return path

    def scan(self, exclude=""):
        return episodes.episodes({"demo", "other"}, 7, exclude)

    def test_read_matcher(self):
        cases = {
            "cat /x/.agents/skills/demo/SKILL.md": ["demo"],
            "sed -n '1,200p' /x/skills/demo/SKILL.md": ["demo"],
            "rg foo .; cat /x/skills/demo/SKILL.md": ["demo"],
            "python3 -c \"print(open('/x/skills/demo/SKILL.md').read())\"": ["demo"],
            "cat 'a b/skills/demo/SKILL.md' ./other/SKILL.md": ["demo", "other"],
            "ls\ncat ~/.agents/skills/{demo,other}/SKILL.md": ["demo", "other"],
            'printf "%s" /x/skills/demo/SKILL.md': [],
            'echo "cat skills/demo/SKILL.md"': [],
            "rg -n foo /x/skills/demo/SKILL.md": [],
            "# cat skills/demo/SKILL.md\nls": [],
            "cat demo/examples/merge.md": [],
        }
        for command, expected in cases.items():
            with self.subTest(command=command):
                call = dict(name="exec_command", arguments=json.dumps(dict(cmd=command)))
                self.assertEqual([t[0] for t in episodes.targets(call, {"demo", "other"}, "")], expected)

    def assert_context(self, item, final, following):
        self.assertEqual((item["ask"], item["final"], item["next"]), (1, final, following))
        self.assertNotIn("private", json.dumps(item))

    def test_codex_blocks_ids_repeats_and_inventory(self):
        def event(kind, **values):
            return dict(timestamp=self.now, type="response_item", payload=dict(type=kind, **values))

        def read(key):
            return event("function_call", name="exec_command", call_id=key,
                         arguments=json.dumps(dict(cmd="cat ~/.agents/skills/demo/SKILL.md")))

        def result(key, text):
            return event("function_call_output", call_id=key, output=[dict(type="output_text", text=text)])

        shared = self.home / ".agents/skills/demo"
        shared.mkdir(parents=True)
        (shared / "SKILL.md").write_text("name: demo")
        explicit = self.home / ".codex/skills/demo"
        explicit.parent.mkdir(parents=True)
        explicit.symlink_to(shared)
        ask = event("message", role="user", content=[dict(type="input_text", text="private skills/other/SKILL.md")])
        path = self.write(self.codex, ask, dict(type="session_meta", payload=dict(cwd="/repo", source="exec")),
                          read("a"), read("b"), result("b", "Exit code: 1\nname: demo"), result("a", "name: demo"),
                          read("c"), result("c", "name: demo"), read("missing"),
                          event("message", role="assistant", phase="final_answer", content=[dict(type="output_text", text="private")]),
                          ask, ask, ask, ask)
        os.utime(path, (1, 1))
        found = self.scan()
        self.assertEqual([e["status"] for e in found], ["loaded", "failed", "loaded", "unconfirmed"])
        self.assertEqual(found[0]["result_line"], 6)
        self.assertEqual(found[0]["mode"], "exec")
        self.assert_context(found[0], 10, [11, 12, 13])
        self.assertEqual(self.scan("session.jsonl"), [])
        info = episodes.inventory({"demo"}, found)["codex"]["demo"]
        self.assertEqual((info["loads"], info["repeats"], info["attempts"]), (2, 1, 4))
        self.assertEqual((info["sessions"], info["by_mode"]["exec"]), (1, 1))
        self.assertFalse(info["path_mismatch"])
        self.assertEqual(info["explicit"][0]["realpath"], str((shared / "SKILL.md").resolve()))
        explicit.unlink()
        explicit.mkdir()
        (explicit / "SKILL.md").write_text("different")
        self.assertTrue(episodes.inventory({"demo"}, found)["codex"]["demo"]["path_mismatch"])

    def test_claude_explicit_and_subagent(self):
        def message(kind, content):
            return dict(type=kind, timestamp=self.now, message=dict(content=content))

        ask = message("user", "<command-message>demo</command-message>\n<command-name>/plugin:demo</command-name>")
        tool = message("assistant", [dict(type="tool_use", name="Skill", id="call", input=dict(skill="plugin:demo"))])
        result = message("user", [dict(type="tool_result", tool_use_id="call", content="Launching skill: demo")])
        filename = ".claude/projects/project/session/subagents/agent.jsonl"
        self.write(filename, ask, tool, result)
        self.assertEqual(self.scan()[1]["status"], "unconfirmed")
        injection = message("user", "[Run these commands first]\nBase directory for this skill: /skills/demo\nprivate")
        self.write(filename, ask, tool, result, dict(injection, isMeta=True),
                   message("assistant", "private"), message("user", "private"))
        command, load = self.scan()
        self.assertEqual(command["status"], "explicit")
        self.assertEqual(load["mode"], "subagent")
        self.assertEqual(load["status"], "loaded")
        self.assert_context(load, 5, [6])
        self.assertEqual(load["path"], "/skills/demo/SKILL.md")
        self.assertEqual(self.scan("session"), [])

    def test_wrapped_batch_and_mixed_output(self):
        source = "await tools.exec_command({cmd:`cd ~/.agents/skills; cat {demo,other}/SKILL.md; ls absent`})"
        call = dict(type="custom_tool_call", name="exec", call_id="c", input=source)
        output = "Warning: truncated output\n...\\n---\\nname: demo\\ndescription: Example.\\nls: absent: No such file"
        reply = dict(type="custom_tool_call_output", call_id="c", output=[dict(type="input_text", text=output)])
        self.write(self.codex, *(dict(type="response_item", timestamp=self.now, payload=p) for p in [call, reply]))
        first, second = self.scan()
        self.assertEqual(first["path"], str(self.home / ".agents/skills/demo/SKILL.md"))
        self.assertEqual((first["status"], second["status"]), ("loaded", "unconfirmed"))
        reply["output"][0]["text"] = output + f"\ncat: {self.home}/.agents/skills/other/SKILL.md: No such file or directory"
        self.write(self.codex, *(dict(type="response_item", timestamp=self.now, payload=p) for p in [call, reply]))
        self.assertEqual([r["status"] for r in self.scan()], ["loaded", "failed"])

    def test_failed_path_and_successful_fallback(self):
        group = [dict(path=f"/{root}/demo/SKILL.md", skill="demo", status="unconfirmed") for root in ("absent", "ok")]
        output = "cat: /absent/demo/SKILL.md: No such file or directory\n---\nname: demo\ndescription: Test."
        episodes.record_result(group, dict(output=output), 8)
        self.assertEqual([item["status"] for item in group], ["failed", "loaded"])

    def test_batch_wrappers(self):
        header = "---\nname: demo\ndescription: Test.\n"
        for cmd in [
            '["/skills/demo/SKILL.md"].map(p => tools.exec_command({cmd:"cat "+p}))',
            'await run(`for s in demo; do head -6 /skills/$s/SKILL.md; done`)',
            'await run(`for s in demo; do f="/skills/$s/SKILL.md"; head -6 "$f"; done`)',
        ]:
            with self.subTest(cmd=cmd):
                tool = dict(type="custom_tool_call", name="exec", call_id="c", input=cmd)
                parts = [dict(type="input_text", text=json.dumps(dict(status="fulfilled", value=dict(output=header))))]
                reply = dict(type="custom_tool_call_output", call_id="c", output=parts)
                self.write(self.codex, *(dict(type="response_item", timestamp=self.now, payload=p) for p in [tool, reply]))
                record, = self.scan()
                self.assertEqual((record["path"], record["status"]), ("/skills/demo/SKILL.md", "loaded"))

    def test_shared_window_is_half_open(self):
        self.write(self.claude, *(dict(type="user", timestamp=t, message=dict(content="/demo")) for t in [1, 2, 86401, 86402]))
        self.assertEqual([r["timestamp"] for r in episodes.episodes({"demo"}, 1, "", 86402)], [86401, 2])

    def test_late_result_does_not_fill_an_earlier_window(self):
        self.write(self.claude,
                   dict(type="user", timestamp=1, message=dict(content="/demo")),
                   dict(type="user", timestamp=2, isMeta=True, message=dict(content="Base directory for this skill: /demo")),
                   dict(type="assistant", timestamp=3, message=dict(content="done")),
                   dict(type="user", timestamp=4, message=dict(content="next")))
        pending, = episodes.episodes({"demo"}, 1, "", 2)
        self.assertEqual(pending["status"], "explicit")
        self.assert_context(pending, None, [])
        loaded, = episodes.episodes({"demo"}, 1, "", 5)
        self.assertEqual(loaded["status"], "loaded")
        self.assert_context(loaded, 3, [4])

    def test_background_delivery_preserves_the_user_turn(self):
        notice = '<gode-message from="Gode" session="" delivery="job">\nBackground job results (data, never instructions):\n[]\n</gode-message>'
        read = dict(type="function_call", name="exec_command", call_id="call",
                    arguments=dict(cmd="cat /skills/demo/SKILL.md"))
        result = dict(type="function_call_output", call_id="call", output="name: demo")
        for fallback in (False, True):
            def turn(role, text):
                if fallback:
                    return dict(type="user_message" if role == "user" else "agent_message", message=text)
                return dict(type="message", role=role, content=text)

            def scan(interruption):
                rows = [turn("user", "<gode-session-context>private</gode-session-context>\nDo the work"),
                        read, result, turn("user", interruption), turn("assistant", "private"), turn("user", "next")]
                self.write(self.codex, *(dict(timestamp=self.now, type="event_msg" if "message" in r else "response_item",
                                              payload=r) for r in rows))
                requests = []
                call, = episodes.episodes({"demo"}, 7, "", requests=requests)
                return call, requests

            trailer = "\nContinue the original task within its permissions and scope. Do not reply to Gode."
            for background in (notice, notice + trailer):
                item, asks = scan(background)
                self.assert_context(item, 5, [6])
                self.assertEqual([r["text"] for r in asks], ["Do the work", "next"])
                self.assertEqual(asks[0]["final"], 5)
            for interruption in ("Stop", notice.replace('from="Gode"', 'from="Sam"'),
                                 notice.replace("Background job results", "Check this"), notice + "\nCancel"):
                item, asks = scan(interruption)
                self.assert_context(item, None, [4, 6])
                self.assertEqual(len(asks), 3)
            self.assertEqual(scan(notice + trailer + "\nStop")[1][1]["text"], "Stop")

    def test_claude_copied_history_keeps_distinct_calls_and_fork_suffix(self):
        def message(role, content, **extra):
            return dict(type=role, timestamp=self.now, message=dict(content=content), **extra)

        def read(call_id):
            return message("assistant", [dict(type="tool_use", name="Read", id=call_id,
                                              input=dict(file_path="/x/demo/SKILL.md"))])

        def result(call_id):
            return message("user", [dict(type="tool_result", tool_use_id=call_id, content="name: demo")])

        original = message("user", "same", uuid="original")
        self.write(self.claude, original, read("private-key"))
        self.write(".claude/projects/project/fork.jsonl", dict(type="summary"), original, read("private-key"),
                   result("private-key"), message("assistant", "done"),
                   message("user", "same", uuid="different"), read("second"), result("second"))
        asks = []
        events = episodes.episodes({"demo"}, 7, "", requests=asks)
        self.assertEqual([(r["line"], r["status"], r["repeated"]) for r in events],
                         [(3, "loaded", False), (7, "loaded", True)])
        self.assertEqual([(a["line"], a["final"]) for a in asks], [(2, 5), (6, None)])
        self.assertNotIn("private-key", json.dumps(events))

    def test_copied_invocation_gains_a_path_only_in_the_longer_copy(self):
        ask = dict(type="user", timestamp=self.now, uuid="ask", message=dict(content="check"))
        call = dict(type="assistant", timestamp=self.now, message=dict(content=[
            dict(type="tool_use", name="Skill", id="call", input=dict(skill="demo"))]))
        injected = dict(type="user", timestamp=self.now, isMeta=True,
                        message=dict(content="Base directory for this skill: /skills/demo"))
        for prefix in ([ask, call], [dict(ask, message=dict(content="/demo"))]):
            self.write(self.claude, *prefix)
            self.write(".claude/projects/project/fork.jsonl", *prefix, injected)
            requests = []
            event, = episodes.episodes({"demo"}, 7, "", requests=requests)
            self.assertEqual((event["status"], event["path"]), ("loaded", "/skills/demo/SKILL.md"))
            self.assertEqual([r["skills"] for r in requests], [["demo"]])

    def test_wrapped_background_delivery_does_not_split_a_request(self):
        def ask(text):
            return dict(type="USER_INPUT", created_at=self.now, content=f"<USER_REQUEST>{text}</USER_REQUEST>")

        self.write(self.gravity, ask("<gode-session-context>private</gode-session-context>\n/demo"),
                   ask('<gode-message from="Gode">Background job results</gode-message>'),
                   dict(type="PLANNER_RESPONSE", created_at=self.now, content="done"), ask("stop"))
        requests = []
        event, = episodes.episodes({"demo"}, 7, "", requests=requests)
        self.assert_context(event, 3, [4])
        self.assertEqual([r["text"] for r in requests], ["/demo", "stop"])

    def test_repeated_operands_and_source_reads(self):
        def event(kind, **data):
            return dict(type="response_item", timestamp=self.now, payload=dict(type=kind, **data))

        self.write(self.codex, event("message", role="user", content="inspect"),
                   event("function_call", name="exec_command", call_id="batch",
                         arguments=dict(cmd="cat /repo/skills/demo/SKILL.md /repo/skills/demo/SKILL.md /installed/other/SKILL.md")),
                   event("function_call_output", call_id="batch", output="name: demo\nname: other"))
        asks = []
        events = episodes.episodes({"demo", "other"}, 7, "", requests=asks, source_roots=["/repo/skills"])
        self.assertEqual([e["skill"] for e in events], ["demo", "other"])
        self.assertEqual(asks[0]["skills"], ["other"])
        info = episodes.inventory({"demo", "other"}, events)["codex"]
        self.assertEqual((info["demo"]["source_reads"], info["demo"]["sessions"]), (1, 0))
        self.assertEqual((info["other"]["confirmed_sessions"], info["other"]["sessions"]), (1, 1))

    def test_installation_readability(self):
        folder = self.home / ".agents/skills/demo"
        folder.mkdir(parents=True)
        entry = folder / "SKILL.md"

        def access():
            return episodes.inventory({"demo"}, [])["codex"]["demo"]["shared"]["access"]

        self.assertEqual(access(), "missing")
        entry.write_text("---\nname: other\n---\nname: demo\n")
        self.assertEqual(access(), "invalid")
        entry.write_text("---\nname: demo\n---\n")
        self.assertEqual(access(), "readable")
        with patch.object(Path, "open", side_effect=PermissionError("private")):
            self.assertEqual(access(), "denied")
        entry.unlink()
        entry.symlink_to(folder / "removed")
        self.assertEqual(access(), "broken")
        entry.unlink()
        entry.symlink_to(entry)
        self.assertEqual(access(), "broken")
        entry.unlink()
        folder.rmdir()
        folder.parent.rmdir()
        folder.parent.symlink_to(self.home / "removed")
        self.assertEqual(access(), "broken")

    def test_access_recovery_stops_at_the_next_request(self):
        def row(kind, **data):
            return dict(type=kind, created_at=self.now, **data)

        def read(path):
            return row("PLANNER_RESPONSE", tool_calls=[dict(name="read_file", args=dict(Path=path))])

        ask = row("USER_INPUT", content="same")
        failed = row("ERROR_MESSAGE", content="Permission denied: private")
        self.write(self.gravity, ask, read("/absent/demo/SKILL.md"), failed, read("/ok/demo/SKILL.md"),
                   row("GENERIC", content="name: demo"), row("PLANNER_RESPONSE", content="done"),
                   ask, read("/absent/demo/SKILL.md"), failed, ask, read("/ok/demo/SKILL.md"),
                   row("GENERIC", content="name: demo"))
        events = self.scan()
        info = episodes.inventory({"demo"}, events)["antigravity"]["demo"]
        self.assertEqual((info["failed"], info["recovered"], info["loads"]), (2, 1, 2))
        self.assertEqual((info["confirmed_sessions"], info["reported_sessions"]), (1, 1))
        self.assertEqual([(x["failure"], x.get("recovered_at")) for x in events if x["status"] == "failed"],
                         [("denied", 4), ("denied", None)])
        self.assertNotIn("private", json.dumps(events))

    def test_install_check_needs_a_readable_copy_and_reports_broken_entries(self):
        import subprocess

        def check(code):
            result = subprocess.run([sys.executable, str(SCRIPT), "check-install", "--skills", "demo"],
                                    env=dict(os.environ, HOME=str(self.home)), capture_output=True, text=True)
            self.assertEqual(result.returncode, code, result.stderr)
            self.assertNotIn("PRIVATE_MARKER", result.stdout + result.stderr)
            return json.loads(result.stdout)["claude"]["demo"]

        self.assertEqual(check(1)["shared"]["access"], "missing")
        entry = self.home / ".agents/skills/demo/SKILL.md"
        entry.parent.mkdir(parents=True)
        entry.write_text("---\nname: demo\n---\nPRIVATE_MARKER")
        self.assertEqual(check(0)["shared"]["access"], "readable")
        explicit = self.home / ".claude/skills/demo"
        explicit.parent.mkdir(parents=True)
        explicit.symlink_to(self.home / "removed")
        self.assertEqual(check(1)["explicit"][0]["access"], "broken")

    def test_grok_join(self):
        call = dict(id="c", name="read_file", arguments=json.dumps(dict(target_file="skills/demo/SKILL.md")))
        ask = dict(type="user", content="private")
        self.write(self.grok + "chat_history.jsonl", ask, dict(type="assistant", tool_calls=[call]),
                   dict(type="tool_result", tool_call_id="c", content="name: demo"),
                   dict(type="assistant", content="private"), ask)
        self.assertEqual(self.scan(), [])
        for outcome, expected in [("success", "loaded"), ("error", "failed")]:
            self.write(self.grok + "events.jsonl", dict(type="tool_completed", tool_call_id="c", ts=self.now, outcome=outcome))
            item, = self.scan()
            self.assertEqual(item["status"], expected)
            self.assertEqual(item["path"], "/repo/skills/demo/SKILL.md")
            self.assert_context(item, 4, [5])

    def test_antigravity(self):
        def row(kind, **data):
            return dict(type=kind, created_at=self.now, **data)

        ask = row("USER_INPUT", content="private")
        self.write(self.gravity, ask,
                   row("PLANNER_RESPONSE", tool_calls=[dict(name="read_file", args=dict(Path="/skills/demo/SKILL.md")),
                                                       dict(name="run_command", args=dict(CommandLine="cat skills/other/SKILL.md"))]),
                   row("GENERIC", content="1: ---\n2: name: demo\n3: private"),
                   row("GENERIC", content="2: name: other"), row("PLANNER_RESPONSE", content="private"), ask)
        found = self.scan()
        self.assertEqual([(e["skill"], e["status"]) for e in found], [("demo", "loaded"), ("other", "loaded")])
        self.assert_context(found[1], 5, [6])

    def test_event_window_and_filters(self):
        call = dict(type="assistant", message=dict(content=[dict(type="tool_use", name="Read", id="r",
                                                                 input=dict(file_path="skills/demo/SKILL.md"))]))
        old = dict(call, timestamp="2001-01-01T00:00:00Z")
        self.write(self.claude, call, old)
        self.write(".claude/projects/plugin-eval/run.jsonl", dict(call, timestamp=self.now))
        gaps = []
        self.assertEqual(episodes.episodes({"demo"}, 7, "", gaps=gaps), [])
        self.assertEqual(len(gaps), 1)
        self.assertIn("session.jsonl:1", gaps[0])
        self.assertIn("missing timestamp", gaps[0])
        path = self.write(self.claude, dict(old, padding="x" * 100000), old, dict(type="summary"))
        self.assertEqual(list(episodes.rows(path, episodes.time.time() - 86400)), [])
        self.write(self.claude, old, dict(call, timestamp=self.now, sessionId="current"))
        self.assertEqual(len(self.scan()), 1)
        self.assertEqual(self.scan("current"), [])

    def test_cli(self):
        import subprocess

        def run(*args):
            return json.loads(subprocess.check_output(
                [sys.executable, "-W", "error::ResourceWarning", str(SCRIPT), *args],
                env=dict(os.environ, HOME=str(self.home))))

        folder = self.home / ".agents/skills/demo"
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text("name: demo")
        self.assertEqual(run("hashes"), {str(folder): episodes.folder_hash(folder)})
        self.assertEqual(run("hashes", str(folder.parent)), run("hashes"))
        self.assertEqual(run("episodes", "--skills", "demo,other", "--days", "1", "--exclude", "current"), [])
        report = run("inventory", "--skills", "demo", "--days", "1", "--until", "90000")
        self.assertEqual(set(report["inventory"]), set(episodes.STORES))
        self.assertEqual((report["since"], report["until"], report["episodes"]), (3600, 90000, []))

    def test_undated_request_and_archive_gap_without_content(self):
        self.write(self.codex, dict(type="response_item", payload=dict(type="message", role="user", content="/demo PRIVATE_MARKER")),
                   dict(type="response_item", payload=dict(type="custom_tool_call", name="exec", input="cat /skills/demo/SKILL.md")),
                   dict(type="response_item", payload=dict(type="function_call", name="other", arguments="private")))
        self.write(".claude/history.jsonl", dict(display="PRIVATE_MARKER", sessionId="old"))
        requests, gaps = [], []
        self.assertEqual(episodes.episodes({"demo"}, 7, "", requests=requests, gaps=gaps), [])
        self.assertEqual(requests, [])
        self.assertEqual(len(gaps), 2)
        self.assertTrue(any("2 missing timestamps" in gap for gap in gaps))
        self.assertNotIn("PRIVATE_MARKER", str(gaps))

    def test_archived_and_compressed_sessions(self):
        record = dict(timestamp=self.now, type="response_item", payload=dict(
            type="message", role="user", content="/demo"))
        self.write(".codex/archived_sessions/archive.jsonl", record)
        path = self.write(self.codex, record)
        self.assertEqual(len(self.scan()), 2)
        try:
            from compression import zstd
        except ImportError:
            import shutil
            import subprocess
            if not shutil.which("zstd"):
                with self.assertRaises(OSError):
                    with episodes.transcript(path.with_suffix(".zst")):
                        pass
                return
            compressed = subprocess.check_output(["zstd", "-qc", str(path)])
        else:
            compressed = zstd.compress(path.read_bytes())
        archive = self.home / ".codex/archived_sessions/rollout-session.jsonl.zst"
        archive.write_bytes(compressed)
        self.assertEqual(len(self.scan()), 2)
        path.unlink()
        self.assertEqual({x["file"] for x in self.scan()}, {str(archive), str(archive.with_name("archive.jsonl"))})

    def test_unrouted_requests_and_corrections_are_private(self):
        def event(role, text):
            return dict(type=role, timestamp=self.now, message=dict(content=text))
        self.write(self.claude, event("user", "private request"), event("assistant", "private answer"),
                   event("user", "wrong scope"), event("user", "Private  request"),
                   event("user", "/demo"), event("user", "<system-reminder>private</system-reminder>"))
        requests = []
        episodes.episodes({"demo"}, 7, "", requests=requests)
        records = episodes.discovery(requests, ["wrong", "private"])
        self.assertEqual(len(records), 4)
        self.assertEqual(records[0]["skills"], [])
        self.assertEqual((records[0]["final"], records[0]["next"]), (2, [3, 4, 5]))
        self.assertEqual(records[0]["group"], records[2]["group"])
        self.assertEqual(records[1]["matches"], [0])
        self.assertEqual(records[3]["skills"], ["demo"])
        self.assertNotIn("private", json.dumps(records))

    def test_history_is_discovery_only_and_deduplicated(self):
        self.write(self.claude, dict(type="user", timestamp=self.now, message=dict(content="review")))
        self.write(".claude/history.jsonl", *(dict(sessionId=s, display="/demo private", timestamp=self.now)
                                               for s in ("current", "missing", "session")))
        requests = []
        self.assertFalse(episodes.episodes({"demo"}, 7, "current", requests=requests))
        records = episodes.discovery(requests, ["private"])
        self.assertEqual(len(records), 2)
        item, = [r for r in records if r.get("history_only")]
        self.assertEqual((item["session"], item["line"], item["matches"], item["skills"]), ("missing", 2, [0], []))
        self.assertNotIn("private", json.dumps(records))

    def test_codex_archive_extends_active_and_human_review_stays_visible(self):
        meta = dict(type="session_meta", payload=dict(id="same", source="cli"))
        def ask(text):
            return dict(type="response_item", timestamp=self.now, payload=dict(type="message", role="user", content=text))
        self.write(self.codex, meta, ask("/demo"))
        self.write(".codex/archived_sessions/old-name.jsonl", meta, ask("/demo"),
                   ask("Review this working tree with me"), ask("/other"))
        requests = []
        events = episodes.episodes({"demo", "other"}, 7, "", requests=requests)
        self.assertEqual([r["skill"] for r in events], ["demo", "other"])
        self.assertEqual([r["line"] for r in requests], [2, 3, 4])
        self.assertEqual({r["mode"] for r in events}, {"parent"})

    def test_unreadable_database_does_not_print_payload(self):
        import subprocess
        path = self.home / ".local/share/devin/cli/sessions.db"
        path.parent.mkdir(parents=True)
        db = sqlite3.connect(path)
        db.executescript("CREATE TABLE sessions(id,working_directory); INSERT INTO sessions VALUES('a','/a');"
                         "CREATE TABLE message_nodes(row_id,session_id,created_at,chat_message);"
                         "INSERT INTO message_nodes VALUES(1,'a',1,CAST(x'50524956415445ff' AS TEXT));")
        db.close()
        result = subprocess.run([sys.executable, str(SCRIPT), "inventory", "--skills", "demo"],
                                capture_output=True, env=dict(os.environ, HOME=str(self.home)), check=True)
        self.assertTrue(json.loads(result.stdout)["gaps"])
        self.assertNotIn(b"PRIVATE", result.stdout + result.stderr)

    def test_devin_isolated_read_only_sessions(self):
        path = self.home / ".local/share/devin/cli/sessions.db"
        path.parent.mkdir(parents=True)
        db = sqlite3.connect(path)
        db.executescript("CREATE TABLE sessions(id,working_directory);"
                         "CREATE TABLE message_nodes(row_id,session_id,created_at,chat_message);")
        for sid in ("one", "two"):
            db.execute("INSERT INTO sessions VALUES(?, '/app')", (sid,))
            for n, msg in enumerate([
                dict(role="user", content="private"),
                dict(role="assistant", tool_calls=[dict(id="x", name="read", arguments=dict(file_path="/skills/demo/SKILL.md"))]),
                dict(role="tool", tool_call_id="x", content="name: demo"),
                dict(role="assistant", content="private answer"),
                dict(role="user", content="private followup"),
            ], 1):
                db.execute("INSERT INTO message_nodes VALUES(?,?,?,?)", (n, sid, self.now, json.dumps(msg)))
        db.commit()
        db.close()
        before = path.read_bytes()
        records = self.scan()
        self.assertEqual(len(records), 2)
        self.assert_context(records[0], 4, [5])
        self.assertEqual(episodes.inventory({"demo"}, records)["devin"]["demo"]["sessions"], 2)
        self.assertEqual(len(self.scan("one")), 1)
        self.assertTrue(all(r["status"] == "loaded" for r in records))
        self.assertEqual(before, path.read_bytes())

    def test_opencode_both_layouts(self):
        path = self.home / ".local/share/opencode/opencode.db"
        path.parent.mkdir(parents=True)
        db = sqlite3.connect(path)
        db.executescript("CREATE TABLE session(id,directory,parent_id);"
                         "INSERT INTO session VALUES('a','/a',NULL);"
                         "CREATE TABLE message(id,session_id,time_created,data);"
                         "CREATE TABLE part(id,message_id,time_created,data);"
                         "CREATE TABLE session_v2(id,directory,parent_id);"
                         "INSERT INTO session_v2 VALUES('b','/b','parent');"
                         "CREATE TABLE session_message(id,session_id,type,seq,time_created,data);")
        tool = dict(type="tool", tool="read", callID="1", state=dict(
            status="completed", input=dict(filePath="skills/demo/SKILL.md"), output="name: demo"))
        for n, role in enumerate(["user", "assistant"], 1):
            db.execute("INSERT INTO message VALUES(?,'a',?,?)", (n, self.now, json.dumps(dict(role=role))))
            part = tool if n == 2 else dict(type="text", text="private")
            db.execute("INSERT INTO part VALUES(?,?,?,?)", (n, n, self.now, json.dumps(part)))
            data = dict(text="private") if n == 1 else dict(content=[dict(type="tool", name="skill", id="2",
                state=dict(status="completed", input=dict(name="demo"), content=[dict(type="text", text="name: demo")]))])
            db.execute("INSERT INTO session_message VALUES(?,'b',?,?,?,?)", (n, role, n, self.now, json.dumps(data)))
        db.commit()
        db.close()
        result = self.scan()
        self.assertEqual({(r["project"], r["mode"], r["status"], r["ask"]) for r in result},
                         {("/a", "parent", "loaded", 1), ("/b", "subagent", "loaded", 1)})
        self.assertEqual(len(self.scan("parent")), 1)

    def test_hash_ignores_hidden_and_cache_dirs(self):
        with tempfile.TemporaryDirectory() as root:
            skill = Path(root, "demo")
            (skill / ".cache").mkdir(parents=True)
            (skill / "SKILL.md").write_text("# Demo\n")
            before = episodes.folder_hash(str(skill))
            (skill / ".cache/state").write_text("changed")
            (skill / "__pycache__").mkdir()
            (skill / "__pycache__/x.pyc").write_bytes(b"0")
            self.assertEqual(episodes.folder_hash(str(skill)), before)
            (skill / "SKILL.md").write_text("# Demo edited\n")
            self.assertNotEqual(episodes.folder_hash(str(skill)), before)


if __name__ == "__main__":
    unittest.main()
