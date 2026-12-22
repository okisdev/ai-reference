#!/usr/bin/env python3
"""Usage: python3 scripts/test-memory-scripts.py. Contract test for the memory scripts check.py, resolve.py, and audit.py."""
import datetime as dt
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[1]
CHECK = REPO / "skills/clean-memory/scripts/check.py"
RESOLVE = REPO / "skills/clean-memory/scripts/resolve.py"
AUDIT = REPO / "skills/clean-memory/scripts/audit.py"

FM = "---\nname: {name}\ndescription: \"{name} fact\"\nmetadata:\n  node_type: memory\n  type: {type}\n---\n\n{body}\n"
HOOK_80 = "OPEN 边界" + "x" * 73
HOOK_81 = "OPEN " + "y" * 76
failures = []
assertions = 0


def expect(condition, label):
    global assertions
    assertions += 1
    if not condition:
        failures.append(label)


def run(*args, cwd=None, workspace="", payload=None):
    env = dict(os.environ, HOME=str(base), GROK_WORKSPACE_ROOT=str(workspace))
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True,
                          env=env, cwd=cwd or base, input=payload)


def write(directory, name, text):
    (directory / name).write_text(text, encoding="utf-8")


def build_bad(directory):
    directory.mkdir()
    write(directory, "MEMORY.md", "\n".join([
        "# Memory index",
        "",
        "- [Good](good.md) — " + HOOK_80,
        "- [Long](long-hook.md) — " + HOOK_81,
        "- [Missing](missing.md) — OPEN orphan link",
        "- [Big](big.md) — OPEN big topic",
        "- [No frontmatter](nofm.md) — OPEN no frontmatter",
        "- [Bad type](badtype.md) — OPEN bad type",
        "- [Top type](toptype.md) — OPEN top level type",
        "- [Finished](good.md) — SHIPPED the relay",
        "Some prose that is not an index bullet",
        "",
    ]))
    write(directory, "good.md", FM.format(name="good", type="project", body="A fact, cited at `a.py:1`."))
    write(directory, "long-hook.md", FM.format(name="long-hook", type="feedback", body="Short."))
    write(directory, "big.md", FM.format(name="big", type="project", body="z" * 5000))
    write(directory, "nofm.md", "No frontmatter here.\n")
    write(directory, "badtype.md", FM.format(name="badtype", type="note", body="Short."))
    write(directory, "toptype.md", "---\nname: toptype\ndescription: \"x\"\ntype: project\n---\n\nShort.\n")
    write(directory, "ARCHIVE.md", "# Archive\n- [Old](old.md) — CLOSED " + "w" * 120 + "\n")
    write(directory, "old.md", FM.format(name="old", type="project", body="o" * 5000))


def build_good(directory):
    directory.mkdir()
    write(directory, "MEMORY.md", "- [Good](good.md) — " + HOOK_80 + "\n- [Other](other.md) — OPEN other\n")
    write(directory, "good.md", FM.format(name="good", type="project", body="A fact."))
    write(directory, "other.md", FM.format(name="other", type="reference", body="Another fact."))


def build_budget(directory):
    directory.mkdir()
    lines = ["- [T{0}](t{0}.md) — OPEN t{0}".format(index) for index in range(201)]
    write(directory, "MEMORY.md", "\n".join(lines) + "\n")
    for index in range(201):
        write(directory, "t{}.md".format(index), FM.format(name="t{}".format(index), type="project", body="x"))


with tempfile.TemporaryDirectory() as temporary:
    base = Path(temporary).resolve()
    bad, good, budget, repo = base / "bad", base / "good", base / "budget", base / "repo"
    build_bad(bad)
    build_good(good)
    build_budget(budget)
    repo.mkdir()

    result = run(CHECK, "--dir", bad, "--json", "--strict")
    expect(result.returncode == 1, "check --strict on bad store exits 1, got {}".format(result.returncode))
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError:
        data = {}
        failures.append("check --json prints JSON: " + result.stdout[:200] + result.stderr[:200])
    found = {(item.get("file"), item.get("rule")) for item in data.get("violations", [])}
    for pair in [("MEMORY.md", "hook-length"), ("MEMORY.md", "finished-status"), ("MEMORY.md", "orphan-line"), ("MEMORY.md", "index-prose"), ("ARCHIVE.md", "archive-file"), ("big.md", "topic-size"), ("old.md", "topic-size"), ("nofm.md", "frontmatter"), ("badtype.md", "frontmatter"), ("toptype.md", "frontmatter")]:
        expect(pair in found, "violation {} reported".format(pair))
    expect({rule for name, rule in found if name == "ARCHIVE.md"} == {"archive-file"}, "ARCHIVE.md is reported once, not checked as an index or a topic")
    for clean in ["good.md", "long-hook.md"]:
        expect(not any(item.get("file") == clean for item in data.get("violations", [])), clean + " has no violation")
    hook_lines = [item for item in data.get("violations", []) if item.get("rule") == "hook-length"]
    expect(len(hook_lines) == 1, "exactly one hook-length violation (80 characters passes, 81 fails), got {}".format(len(hook_lines)))
    expect(len([item for item in data.get("violations", []) if item.get("file") == "nofm.md"]) == 1, "a file without frontmatter yields exactly one violation")
    expect(data.get("limits") == {"hook_chars": 80, "topic_bytes": 4096, "index_lines": 200, "index_bytes": 25600}, "limits object matches the contract")
    expect(isinstance(data.get("index"), dict) and data["index"].get("lines") == 11, "index lines counted, got {}".format(data.get("index")))

    result = run(CHECK, "--dir", bad)
    expect(result.returncode == 0, "check without --strict exits 0")
    expect("topic-size" in result.stdout and "violations" in result.stdout, "text output names rules and a summary line")

    result = run(CHECK, bad / "big.md", "--json")
    data = json.loads(result.stdout or "{}")
    expect({item.get("file") for item in data.get("violations", [])} == {"big.md"}, "FILE mode checks only the named file")
    expect(data.get("index") is None, "FILE mode without MEMORY.md reports index null")

    result = run(CHECK, bad / "ARCHIVE.md", "--json")
    data = json.loads(result.stdout or "{}")
    rules = {(item.get("file"), item.get("rule")) for item in data.get("violations", [])}
    expect(rules == {("ARCHIVE.md", "archive-file")}, "FILE mode on ARCHIVE.md reports the archive, got {}".format(sorted(rules)))

    result = run(CHECK, "--dir", good, "--strict")
    expect(result.returncode == 0 and "clean" in result.stdout, "clean store passes --strict and prints clean")

    result = run(CHECK, "--dir", budget, "--json", "--strict")
    data = json.loads(result.stdout or "{}")
    expect(any(item.get("rule") == "index-budget" for item in data.get("violations", [])), "index over 200 lines reports index-budget")

    result = run(CHECK, "--bogus")
    expect(result.returncode == 2, "unknown flag exits 2")

    result = run(CHECK, "--dir", base / "nowhere")
    expect(result.returncode == 0 and "No memory store" in result.stdout, "missing store prints No memory store and exits 0")
    expect(run(CHECK, "--dir", base / "nowhere", "--strict").returncode == 1, "a missing store never passes a strict check")
    expect(run(AUDIT, base / "nowhere").returncode == 2, "a missing repository is an error, not a crash")

    spec = importlib.util.spec_from_file_location("memory_check", CHECK)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    expect(hasattr(module, "LIMITS") and hasattr(module, "check"), "module exposes LIMITS and check()")
    if hasattr(module, "check"):
        expect(any(item["rule"] == "topic-size" for item in module.check(bad)["violations"]), "check(directory) returns the same violations")

    def hook(payload):
        return run(CHECK, "--hook", payload=payload if isinstance(payload, str) else json.dumps(payload))

    main = base / "project_one.v2"
    linked = base / "linked"
    env = dict(os.environ, HOME=str(base))
    subprocess.run(["git", "init", "-q", str(main)], check=True, env=env)
    subprocess.run(["git", "-C", str(main), "worktree", "add", "-q", "--orphan", str(linked)], check=True, env=env)
    subdir = linked / "src"
    subdir.mkdir()
    key = re.sub("[^a-zA-Z0-9]", "-", str(main))
    wiki = base / ".gode" / "wiki" / key / "Memory"
    legacy = base / ".claude" / "projects" / key / "memory"

    def resolved():
        return json.loads(run(RESOLVE, "--cwd", subdir, "--json").stdout)

    missing = resolved()
    expect(not missing["exists"] and missing["dir"] == str(legacy) and missing["root"] == str(main),
           "a missing standalone store targets the encoded main worktree")
    expect("create MEMORY.md" in run(RESOLVE, cwd=subdir).stdout and not legacy.exists(),
           "standalone first write guidance creates nothing")
    legacy.mkdir(parents=True)
    write(legacy, "MEMORY.md", "- [Guide](guide.md) — OPEN guide\n")
    write(legacy, "guide.md", FM.format(name="guide", type="reference", body="A fact."))
    expect(resolved()["dir"] == str(legacy) and run(CHECK, "--strict", cwd=subdir).returncode == 0
           and run(AUDIT, subdir, "--strict").returncode == 0, "standalone Claude resolves, checks and audits from a linked worktree")
    (legacy / "MEMORY.md").unlink()
    wiki.parent.mkdir(parents=True)
    missing = resolved()
    expect(not missing["exists"] and missing["dir"] == str(wiki) and str(legacy) in missing["tried"],
           "an empty workspace targets its wiki for the first write")
    guidance = run(RESOLVE, cwd=subdir).stdout
    expect("workspace memory" in guidance and ".claude" not in guidance and not wiki.exists() and not (legacy / "MEMORY.md").exists(),
           "wiki first write guidance does not create a second store")
    wiki.mkdir()
    write(legacy, "MEMORY.md", "- [Guide](guide.md) — OPEN guide\n")
    unnamed = "---\ndescription: Guide\ntype: reference\n---\n\nA fact.\n"
    write(legacy, "guide.md", unnamed)
    expect(resolved()["dir"] == str(legacy), "an empty wiki leaves an existing Claude index active")
    expect(run(CHECK, "--strict", cwd=subdir).returncode == 1, "standalone checks require name and metadata.type")
    write(wiki, "MEMORY.md", "- [Guide](guide.md) — OPEN guide\n- [Note](note.md) — OPEN note\n")
    write(wiki, "guide.md", unnamed)
    write(wiki, "note.md", unnamed.replace("description:", 'name: ""\ndescription:'))
    active = resolved()
    expect(active["exists"] and active["index"] == str(wiki / "MEMORY.md") and active["root"] == str(main),
           "the main workspace wiki wins when both indexes exist")
    for script, field in [(RESOLVE, "dir"), (CHECK, "dir"), (AUDIT, "memory")]:
        result = run(script, "--json", workspace=subdir)
        data = json.loads(result.stdout)
        expect(result.returncode == 0 and data[field] == str(wiki), script.name + " honors the workspace override")
    expect(not data["format"]["violations"] and [topic["type"] for topic in data["topics"]] == ["reference", "reference"],
           "audit recognizes wiki types with missing and empty names")
    expect(run(AUDIT, subdir, "--strict").returncode == 0, "audit follows the linked worktree to the wiki")
    expect(run(AUDIT, subdir, "--memory", legacy, "--strict").returncode == 1, "explicit audit store wins")
    expect(run(CHECK, "--dir", wiki, "--strict").returncode == 0, "explicit wiki checks accept stored wiki topics")
    write(wiki, "note.md", "---\ndescription: Guide\n---\n\nA fact.\n")
    expect(run(CHECK, "--dir", wiki, "--strict").returncode == 0, "a service topic may have only a description")
    write(wiki, "note.md", "---\ndescription: Guide\n---\n")
    expect("empty-content" in run(CHECK, "--dir", wiki, "--strict").stdout, "an empty service topic is still invalid")
    write(wiki, "note.md", unnamed)
    (wiki.parent / "Documents").mkdir()
    write(wiki.parent / "Documents", "archive.md", "# ARCHIVE\n")
    expect("archive-file" in run(CHECK, "--dir", wiki, "--strict").stdout, "an archive the service moved beside the wiki store is reported")
    write(wiki.parent / "Documents", "archive.md", "# Reading list\n\nNotes on archives.\n")
    expect("archive-file" not in run(CHECK, "--dir", wiki, "--strict").stdout, "an unrelated document named archive.md is left alone")
    (wiki.parent / "Documents" / "archive.md").unlink()
    result = run(CHECK, "--dir", legacy, "--json", "--strict", cwd=subdir)
    expect(result.returncode == 1 and {v["detail"] for v in json.loads(result.stdout)["violations"]} == {"missing name", "missing metadata.type"},
           "explicit Claude directory stays strict with a wiki present")
    listed = run(RESOLVE, cwd=subdir).stdout
    backups = base / ".local" / "state" / "clean-memory" / key
    expect("backups " + str(backups) in listed, "resolve names the snapshot folder outside the store")
    expect("last cleanup never" in run(AUDIT, subdir).stdout, "a store without a snapshot was never cleaned")
    (backups / "2026-01-02").mkdir(parents=True)
    (backups / "2026-01-05-0930").mkdir()
    (backups / "9999-01-01").mkdir()
    (backups / "notes").mkdir()
    age = (dt.date.today() - dt.date(2026, 1, 5)).days
    expect("last cleanup {} days ago".format(age) in run(AUDIT, subdir).stdout, "the newest snapshot dates the last cleanup from a linked worktree")
    index = (wiki / "MEMORY.md").read_text(encoding="utf-8")
    write(wiki, "MEMORY.md", index + "- [Gone](gone.md) — hunter2 is the password\n- [Relay](gone.md) — #402 CLOSED\n")
    expect("hunter2" not in run(AUDIT, subdir).stdout + run(AUDIT, subdir, "--json").stdout, "the audit names an orphan line without printing its hook")
    expect("finished-status" in run(CHECK, "--dir", wiki, "--strict").stdout, "a finished status anywhere in a hook is reported")
    write(wiki, "MEMORY.md", index)
    home_store = base / ".gode" / "wiki" / re.sub("[^a-zA-Z0-9]", "-", str(base)) / "Memory"
    home_store.mkdir(parents=True)
    write(home_store, "MEMORY.md", "- [Host](host.md) — OPEN host\n")
    write(home_store, "host.md", FM.format(name="host", type="reference", body="The service reads `app/lib/proxy.ts`."))
    data = json.loads(run(AUDIT, base, "--json").stdout)
    expect(data["memory"] == str(home_store) and not data["dead_anchors"] and data["summary"]["paths"]["cross_repo"] == 1,
           "a relative path in the home store belongs to another repository, not to a dead anchor")
    legacy.rename(legacy.with_name("unused"))
    expect(resolved()["dir"] == str(wiki) and not legacy.exists(), "wiki alone needs no Claude store")

    guide = wiki / "guide.md"
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(guide)},
                   "tool_response": {"filePath": str(guide), "originalFile": unnamed.replace("A fact.", "Old.")}})
    expect(result.returncode == 0 and not result.stderr, "editing existing unnamed wiki content introduces no violation")
    patch = "*** Begin Patch\n*** Add File: guide.md\n" + "".join("+" + line for line in unnamed.splitlines(True)) + "*** End Patch"
    for payload in [
        {"tool_name": "Write", "tool_input": {"file_path": str(guide), "content": unnamed},
         "tool_response": {"filePath": str(guide), "originalFile": None}},
        {"tool_name": "apply_patch", "cwd": str(wiki), "tool_input": {"command": patch}, "tool_response": "Success"},
        {"toolName": "Write", "workspaceRoot": str(wiki), "toolInput": {"path": "guide.md", "contents": unnamed}, "toolResult": "Success"},
    ]:
        result = hook(payload)
        expect(result.returncode == 2 and "missing name" in result.stderr, "new wiki topics require names for every write payload")
    named = unnamed.replace("description:", "name: guide\ndescription:")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(guide)},
                   "tool_response": {"filePath": str(guide), "originalFile": named}})
    expect(result.returncode == 2 and "missing name" in result.stderr, "a wiki edit cannot remove an existing name")
    for tool, old, new in [("search_replace", "old_string", "new_string"), ("hashline_edit", "find", "replace")]:
        result = hook({"toolName": tool, "toolInput": {"path": str(guide), old: "name: guide\n", new: ""}, "toolResult": "Success"})
        expect(result.returncode == 2 and "missing name" in result.stderr, tool + " catches deletion without originalFile")
        result = hook({"toolName": tool, "toolInput": {"path": str(guide), old: "Old sentence.\n", new: ""}, "toolResult": "Success"})
        expect(result.returncode == 0, tool + " ignores existing unnamed topics on unrelated deletion")
    write(wiki, "guide.md", named)
    result = hook({"toolName": "Write", "toolInput": {"path": str(guide), "contents": named}, "toolResult": "Success"})
    expect(result.returncode == 0, "a named wiki topic passes the write hook")
    write(wiki, "guide.md", named.replace("reference", "unknown").replace("description: Guide", "description:"))
    result = run(CHECK, guide, "--json", "--strict")
    expect(result.returncode == 1 and {v["detail"] for v in json.loads(result.stdout)["violations"]} == {"missing description", "invalid type: unknown"},
           "wiki file checks enforce description and allowed types")
    result = hook({"toolName": "hashline_edit", "workspaceRoot": str(wiki), "toolInput": {"target_file": "guide.md", "find": "reference", "replace": "unknown"}, "toolResult": "Success"})
    expect(result.returncode == 2 and "invalid type" in result.stderr, "wiki edit hooks catch invalid type changes")
    write(wiki, "MEMORY.md", "Status: done\n")
    result = hook({"tool_name": "search_replace", "tool_input": {"file_path": str(wiki / "MEMORY.md"), "old_string": "# Index", "new_string": "Status: done"}, "tool_response": "Success"})
    expect(result.returncode == 2 and "dated-status" in result.stderr and "index-prose" in result.stderr, "wiki index hooks enforce added line checks")

    store = base / ".claude" / "projects" / "hook-project" / "memory"
    store.parent.mkdir(parents=True)
    build_bad(store)
    index = store / "MEMORY.md"
    before = index.read_text(encoding="utf-8")
    long_line = "- [New](good.md) — " + "n" * 90
    index.write_text(before + long_line + "\n", encoding="utf-8")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(index), "old_string": "x", "new_string": long_line}, "tool_response": {"filePath": str(index), "originalFile": before}})
    expect(result.returncode == 2, "hook exits 2 when the lines an edit added break the format, got {}".format(result.returncode))
    expect("hook-length" in result.stderr and ":12:" in result.stderr, "hook names the added line and its number: " + result.stderr[:300])
    expect(result.stderr.count("hook-length") == 1 and "index-prose" not in result.stderr and "orphan-line" not in result.stderr, "hook ignores the older violations already in the index")

    finished_line = "- [Done](good.md) — SHIPPED the relay"
    index.write_text(before + finished_line + "\n", encoding="utf-8")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(index), "old_string": "x", "new_string": finished_line}, "tool_response": {"filePath": str(index), "originalFile": before}})
    expect(result.returncode == 2 and result.stderr.count("finished-status") == 1, "hook blocks an added index line for finished work: " + result.stderr[:300])

    good_line = "- [Fine](good.md) — OPEN fine"
    index.write_text(before + good_line + "\n", encoding="utf-8")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(index), "old_string": "x", "new_string": good_line}, "tool_response": {"filePath": str(index), "originalFile": before}})
    expect(result.returncode == 0 and not result.stderr.strip(), "hook passes a compliant added line in an index with older violations")

    budget_store = base / ".claude" / "projects" / "budget-project" / "memory"
    budget_store.parent.mkdir(parents=True)
    build_budget(budget_store)
    budget_index = budget_store / "MEMORY.md"
    budget_lines = budget_index.read_text(encoding="utf-8").splitlines(keepends=True)
    at_limit = "".join(budget_lines[:200])
    budget_index.write_text(at_limit + budget_lines[200], encoding="utf-8")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(budget_index), "old_string": "", "new_string": budget_lines[200]}, "tool_response": {"filePath": str(budget_index), "originalFile": at_limit}})
    expect(result.returncode == 2 and "index-budget: 201 lines (limit 200)" in result.stderr, "hook blocks an edit that grows the index past 200 lines: " + result.stderr[:300])

    over_limit = budget_index.read_text(encoding="utf-8") + "- [Extra](t0.md) — OPEN extra\n"
    budget_index.write_text(over_limit, encoding="utf-8")
    budget_index.write_text(over_limit.replace("- [Extra](t0.md) — OPEN extra\n", ""), encoding="utf-8")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(budget_index), "old_string": "- [Extra](t0.md) — OPEN extra\n", "new_string": ""}, "tool_response": {"filePath": str(budget_index), "originalFile": over_limit}})
    expect(result.returncode == 0 and not result.stderr.strip(), "hook passes an edit that removes a line while the index remains over budget")

    wide_line = "- [Wide](t0.md) — " + "界" * 70 + "\n"
    wide_before = wide_line * (25600 // len(wide_line.encode("utf-8")))
    wide_after = wide_before + wide_line
    budget_index.write_text(wide_after, encoding="utf-8")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(budget_index), "old_string": "", "new_string": wide_line}, "tool_response": {"filePath": str(budget_index), "originalFile": wide_before}})
    expect(result.returncode == 2 and "index-budget" in result.stderr and "bytes (limit 25600)" in result.stderr, "hook blocks an edit that crosses the byte budget: " + result.stderr[:300])
    result = hook({"tool_name": "Write", "tool_input": {"file_path": str(budget_index), "content": wide_after}, "tool_response": {"type": "create", "filePath": str(budget_index), "originalFile": None}})
    expect(result.returncode == 2 and "index-budget" in result.stderr, "hook blocks a new index that exceeds the byte budget")

    fresh = base / ".claude" / "projects" / "fresh-project" / "memory"
    fresh.mkdir(parents=True)
    (fresh / "MEMORY.md").write_text("- [Long](long.md) — " + "q" * 90 + "\n", encoding="utf-8")
    result = hook({"tool_name": "Write", "tool_input": {"file_path": str(fresh / "MEMORY.md"), "content": ""}, "tool_response": {"type": "create", "filePath": str(fresh / "MEMORY.md"), "originalFile": None}})
    expect(result.returncode == 2 and "hook-length" in result.stderr and "orphan-line" in result.stderr, "a new index file has every line checked")

    result = hook({"tool_name": "Write", "tool_input": {"file_path": str(store / "big.md"), "content": ""}, "tool_response": {"type": "update", "filePath": str(store / "big.md"), "originalFile": "old"}})
    expect(result.returncode == 2 and "topic-size" in result.stderr, "hook reports an oversized topic write")
    big_topic = store / "big.md"
    original_big = big_topic.read_text(encoding="utf-8")
    smaller_big = original_big.replace("z" * 5000, "z" * 4800)
    big_topic.write_text(smaller_big, encoding="utf-8")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(big_topic), "old_string": "z" * 5000, "new_string": "z" * 4800}, "tool_response": {"filePath": str(big_topic), "originalFile": original_big}})
    expect(result.returncode == 0 and not result.stderr.strip(), "hook passes an edit that shrinks an already oversized topic")
    larger_big = smaller_big.replace("z" * 4800, "z" * 4801)
    big_topic.write_text(larger_big, encoding="utf-8")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(big_topic), "old_string": "z" * 4800, "new_string": "z" * 4801}, "tool_response": {"filePath": str(big_topic), "originalFile": smaller_big}})
    expect(result.returncode == 2 and "topic-size" in result.stderr, "hook blocks an edit that grows an already oversized topic")
    new_topic = store / "new-big.md"
    new_topic.write_text(FM.format(name="new-big", type="project", body="z" * 5000), encoding="utf-8")
    result = hook({"tool_name": "Write", "tool_input": {"file_path": str(new_topic), "content": new_topic.read_text(encoding="utf-8")}, "tool_response": {"type": "create", "filePath": str(new_topic), "originalFile": None}})
    expect(result.returncode == 2 and "topic-size" in result.stderr, "hook blocks a new oversized topic")
    broken_topic = store / "badtype.md"
    original_broken = broken_topic.read_text(encoding="utf-8")
    broken_topic.write_text(original_broken.replace("Short.", "Longer body."), encoding="utf-8")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(broken_topic), "old_string": "Short.", "new_string": "Longer body."}, "tool_response": {"filePath": str(broken_topic), "originalFile": original_broken}})
    expect(result.returncode == 0 and not result.stderr.strip(), "hook passes a body edit when the topic frontmatter was already broken")
    result = hook({"tool_name": "Write", "tool_input": {"file_path": str(store / "good.md"), "content": ""}, "tool_response": {"type": "update", "filePath": str(store / "good.md"), "originalFile": "old"}})
    expect(result.returncode == 0 and not result.stderr.strip(), "hook passes a compliant topic write")
    result = hook({"tool_name": "Write", "tool_input": {"file_path": str(store / "old.md"), "content": ""}, "tool_response": {"type": "update", "filePath": str(store / "old.md"), "originalFile": "old"}})
    expect(result.returncode == 2 and "topic-size" in result.stderr, "hook applies the size limit to a topic only an archive lists")
    result = hook({"tool_name": "Edit", "tool_input": {"file_path": str(store / "ARCHIVE.md"), "old_string": "a", "new_string": "b"}, "tool_response": {"filePath": str(store / "ARCHIVE.md"), "originalFile": ""}})
    expect(result.returncode == 2 and "archive-file" in result.stderr, "hook blocks a write to ARCHIVE.md")
    result = hook({"tool_name": "Write", "tool_input": {"file_path": str(repo / "notes.md"), "content": ""}, "tool_response": {"type": "create", "filePath": str(repo / "notes.md"), "originalFile": None}})
    expect(result.returncode == 0 and not result.stderr.strip() and not result.stdout.strip(), "hook ignores files outside a memory store")
    lookalike = base / "lookalike"
    build_bad(lookalike)
    result = hook({"tool_name": "Write", "tool_input": {"file_path": str(lookalike / "big.md"), "content": ""}, "tool_response": {"type": "update", "filePath": str(lookalike / "big.md"), "originalFile": "old"}})
    expect(result.returncode == 0 and not result.stderr.strip(), "hook ignores a directory that merely holds a MEMORY.md outside .claude/projects/<name>/memory")
    result = hook("not json")
    expect(result.returncode == 0, "hook exits 0 on a payload it cannot parse")

    dated_store = base / ".claude" / "projects" / "-x" / "memory"
    dated_store.mkdir(parents=True)
    dated_index = dated_store / "MEMORY.md"
    dated_topic = dated_store / "topic.md"
    write(dated_topic.parent, "topic.md", FM.format(name="topic", type="project", body="A current fact."))
    before = "- [Topic](topic.md) — OPEN current fact\n"
    dated_line = "- [Accounts](topic.md) — accounts prod is PlanetScale since 2026-10-19"
    write(dated_store, "MEMORY.md", before + dated_line + "\n")
    patch = "*** Begin Patch\n*** Update File: .claude/projects/-x/memory/MEMORY.md\n@@\n+{}\n*** End Patch".format(dated_line)
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(base)})
    expect(result.returncode == 2 and "MEMORY.md:2: dated-status" in result.stderr, "Codex index patch catches a dated hook: " + result.stderr[:300])
    expect("rewrite what this write added" in result.stderr, "Codex hook keeps the closing line")

    duplicate = "- [Topic](topic.md) — since 2026-10-15"
    write(dated_store, "MEMORY.md", "# Index\n" + duplicate + "\n" + duplicate + "\n")
    patch = "*** Begin Patch\n*** Update File: MEMORY.md\n@@\n # Index\n+{}\n*** End Patch".format(duplicate)
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(dated_store)})
    expect(result.returncode == 2 and "MEMORY.md:2: dated-status" in result.stderr and "MEMORY.md:3: dated-status" not in result.stderr, "Codex patch attributes a duplicate dated line to its actual insertion: " + result.stderr[:300])

    topic_status = "fixed on 2026-10-15"
    write(dated_store, "topic.md", FM.format(name="topic", type="project", body=topic_status))
    for label, ending in [("no header", ""), ("end of file", "*** End of File\n")]:
        patch = "*** Begin Patch\n*** Update File: topic.md\n+{}\n{}*** End Patch".format(topic_status, ending)
        result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(dated_store)})
        expect(result.returncode == 2 and "topic.md:9: dated-status" in result.stderr, "Codex topic patch with {} catches a dated status: {}".format(label, result.stderr[:300]))

    for label, middle in [("blank context", "\n\n+{}\n*** End Patch"), ("end marker blanks", "\n+{}\n*** End of File\n\n\n*** End Patch"), ("pre-end blanks", "\n+{}\n\n\n*** End Patch")]:
        patch = "*** Begin Patch\n*** Update File: topic.md\n@@" + middle.format(topic_status)
        result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(dated_store)})
        expect(result.returncode == 2 and "topic.md:9: dated-status" in result.stderr, "Codex {} accepts the patch and catches a dated status: {}".format(label, result.stderr[:300]))

    original_topic = FM.format(name="topic", type="project", body="Current fact.")
    write(dated_store, "topic.md", original_topic.replace('description: "topic fact"\n', ""))
    patch = "*** Begin Patch\n*** Update File: topic.md\n@@\n name: topic\n-description: Current facts\n metadata:\n*** End Patch"
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(dated_store)})
    expect(result.returncode == 2 and "frontmatter: missing description" in result.stderr, "Codex deletion reconstructs the prior description and catches missing-description: " + result.stderr[:300])

    patch = "*** Begin Patch\n*** Update File: topic.md\n@@\n-description: Current facts\n*** End Patch"
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(dated_store)})
    expect(result.returncode == 2 and "frontmatter: missing description" in result.stderr, "Codex deletion without context catches missing-description: " + result.stderr[:300])

    write(dated_store, "topic.md", original_topic.replace('description: "topic fact"\n', "").replace("Current fact.", "deployed 2026-10-15"))
    patch = ("*** Begin Patch\n*** Update File: topic.md\n@@\n+deployed 2026-10-15\n"
             "@@\n name: topic\n-description: Current facts\n metadata:\n*** End Patch")
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(dated_store)})
    expect(result.returncode == 2 and "frontmatter: missing description" in result.stderr and "topic.md:8: dated-status" in result.stderr, "Codex falls back to an earlier match for a later chunk: " + result.stderr[:300])

    patch = "*** Begin Patch\n*** Update File: topic.md\n@@\n+line absent from file\n*** End Patch"
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(dated_store)})
    expect(result.returncode == 0 and not result.stderr.strip(), "Codex silently skips a file whose new chunk cannot be found")

    old_body = "x" * 4300
    new_body = "x" * 4200
    write(dated_store, "topic.md", FM.format(name="topic", type="project", body="start\nadded\n{}\nend".format(new_body)))
    patch = ("*** Begin Patch\n*** Update File: topic.md\n@@\n start\n+added\n"
             "*** Update File: topic.md\n@@\n-{}\n+{}\n end\n*** End Patch".format(old_body, new_body))
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(dated_store)})
    expect(result.returncode == 0 and not result.stderr.strip(), "Codex groups sections by destination and passes a topic that shrinks overall: " + result.stderr[:300])

    before_topic = FM.format(name="topic", type="project", body="x" * 3950)
    growth = "y" * 220
    write(dated_store, "topic.md", before_topic + growth + "\n")
    patch = "*** Begin Patch\n*** Update File: .claude/projects/-x/memory/topic.md\n@@\n+{}\n*** End Patch".format(growth)
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(base)})
    expect(len(before_topic.encode("utf-8")) <= 4096 and result.returncode == 2 and "topic-size" in result.stderr, "Codex patch detects topic growth past 4096 bytes")

    outside = repo / "notes.md"
    write(repo, "notes.md", "Status: done\n")
    patch = "*** Begin Patch\n*** Add File: notes.md\n+Status: done\n*** End Patch"
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(repo)})
    expect(result.returncode == 0 and not result.stderr.strip(), "Codex patch outside a store is ignored")
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": "*** Update File: MEMORY.md\n+{}\n*** End Patch".format(dated_line)}, "tool_response": "Success", "cwd": str(dated_store)})
    expect(result.returncode == 0 and not result.stderr.strip(), "Codex patch without Begin Patch exits silently")
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": 42}, "tool_response": "Success", "cwd": str(dated_store)})
    expect(result.returncode == 0 and not result.stderr.strip(), "Codex patch with a non-string command exits silently")

    for label, payload in [
        ("snake_case", {"tool_name": "search_replace", "tool_input": {"file_path": str(dated_topic), "old_string": "A current fact.", "new_string": "deployed 2026-10-15"}, "tool_response": "Success"}),
        ("camelCase", {"toolName": "hashline_edit", "toolInput": {"target_file": "topic.md", "find": "A current fact.", "replace": "deployed 2026-10-15"}, "toolResult": "Success", "workspaceRoot": str(dated_store)}),
    ]:
        write(dated_store, "topic.md", FM.format(name="topic", type="project", body="deployed 2026-10-15"))
        result = hook(payload)
        expect(result.returncode == 2 and "topic.md:9: dated-status" in result.stderr, "Grok {} edit catches a dated status: {}".format(label, result.stderr[:300]))

    write(dated_store, "topic.md", FM.format(name="topic", type="project", body="Relay deployed 2026-10-15."))
    result = hook({"toolName": "hashline_edit", "toolInput": {"target_file": "topic.md", "find": "pending", "replace": "deployed 2026-10-15"}, "toolResult": "Success", "workspaceRoot": str(dated_store)})
    expect(result.returncode == 2 and "topic.md:9: dated-status" in result.stderr, "Grok substring edit checks the changed line: " + result.stderr[:300])

    write(dated_store, "MEMORY.md", "- [Topic](topic.md) — OPEN current\n- [Verified](verified.md) — OPEN verified\n")
    write(dated_store, "topic.md", FM.format(name="topic", type="project", body="Status: done\n```text\nStatus: dated code\n```"))
    write(dated_store, "verified.md", "---\nname: verified\ndescription: fact\nverified: 2026-10-12\nmetadata:\n  type: project\n---\n\nCurrent fact.\n")
    result = run(CHECK, "--dir", dated_store, "--json", "--strict")
    data = json.loads(result.stdout or "{}")
    dated = [(item["file"], item["line"]) for item in data.get("violations", []) if item["rule"] == "dated-status"]
    expect(result.returncode == 1 and dated == [("topic.md", 9)], "check --dir flags body status but skips fenced status and frontmatter date: {}".format(dated))
    result = run(CHECK, dated_store / "verified.md", "--json", "--strict")
    data = json.loads(result.stdout or "{}")
    expect(result.returncode == 0 and not data.get("violations"), "FILE mode ignores a frontmatter verified date")

    write(dated_store, "MEMORY.md", "- [Topic](topic.md) — Last updated\n- [Verified](verified.md) — OPEN verified\n")
    result = run(CHECK, dated_store / "MEMORY.md", "--json")
    data = json.loads(result.stdout or "{}")
    expect(any(item["rule"] == "dated-status" and item["line"] == 1 for item in data.get("violations", [])), "FILE mode checks dated status in the index")

    moved = dated_store / "moved.md"
    fresh = dated_store / "fresh.md"
    write(dated_store, "moved.md", FM.format(name="moved", type="project", body="Status: done"))
    fresh_text = FM.format(name="fresh", type="project", body="fixed on 2026-10-15")
    write(dated_store, "fresh.md", fresh_text)
    patch = ("*** Begin Patch\n*** Delete File: missing.md\n*** Update File: old.md\n*** Move to: moved.md\n+Status: done\n"
             "*** Add File: fresh.md\n" + "\n".join("+" + line for line in fresh_text.splitlines()) + "\n*** End Patch")
    result = hook({"tool_name": "apply_patch", "tool_input": {"command": patch}, "tool_response": "Success", "cwd": str(dated_store)})
    expect(result.returncode == 2 and "moved.md:9: dated-status" in result.stderr and "fresh.md:9: dated-status" in result.stderr, "Codex checks every existing file in a patch, including move and add targets: " + result.stderr[:300])

    result = hook({"toolName": "Write", "toolInput": {"path": str(fresh), "contents": fresh_text}, "toolResult": "Success"})
    expect(result.returncode == 2 and "fresh.md:9: dated-status" in result.stderr, "Grok whole-file contents checks every body line")

    dated_examples = ["Last updated", "Status: done", "as of 2026-10-19", "updated 2026-10-19", "updated on 2026-10-19", "on 2026-10-19", "since 2026-10-19", "(2026-10-19)", "## Milestone 2026-10-19"]
    dated_examples.extend("{} on 2026-10-19".format(verb) for verb in ("shipped", "deployed", "implemented", "merged", "released", "landed", "fixed"))
    write(dated_store, "fresh.md", FM.format(name="fresh", type="project", body="\n".join(dated_examples)))
    result = run(CHECK, fresh, "--json")
    data = json.loads(result.stdout or "{}")
    expect(len([item for item in data.get("violations", []) if item["rule"] == "dated-status"]) == len(dated_examples), "check mode recognizes every dated status form")

    result = run(AUDIT, repo, "--memory", bad, "--strict")
    expect(result.returncode == 1, "audit --strict fails on format violations")
    expect("Format problems" in result.stdout and "topic-size" in result.stdout, "audit prints a Format problems section")
    result = run(AUDIT, repo, "--memory", bad, "--json")
    data = json.loads(result.stdout or "{}")
    expect(bool(data.get("format", {}).get("violations")), "audit JSON carries format.violations")
    expect(data.get("summary", {}).get("format_violations") == len(data.get("format", {}).get("violations", [])), "summary.format_violations matches")
    big = next((topic for topic in data.get("topics", []) if topic.get("topic") == "big"), {})
    expect("oversized" in big.get("flags", []), "a 5000 byte topic is flagged oversized (limit from check.py)")
    anchors_repo = base / "anchors-repo"
    (anchors_repo / "src").mkdir(parents=True)
    (anchors_repo / "src" / "live.ts").write_text("x\n", encoding="utf-8")
    (anchors_repo / "app" / "[[...slug]]").mkdir(parents=True)
    (anchors_repo / "app" / "[[...slug]]" / "page.tsx").write_text("x\n", encoding="utf-8")
    subprocess.run(["git", "init", "-q", str(anchors_repo)], check=True)
    subprocess.run(["git", "-C", str(anchors_repo), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(anchors_repo), "remote", "add", "origin", "https://github.com/self-owner/self-repo.git"], check=True)
    anchors_store = base / "anchors-store"
    anchors_store.mkdir()
    write(anchors_store, "MEMORY.md", "- [Anchors](anchors.md) — OPEN anchors\n")
    body = "\n".join([
        "Live at `src/live.ts:14-63` and `src/live.ts:246,251` and `src/live.ts:resolveRegistryItemUrl`.",
        "Upstream `registry/foo.ts` lives in shadcn-ui/ui, not here.",
        "See https://github.com/vercel/streamdown for `lib/parse.ts`.",
        "Routes like `app/[[...slug]]/page.tsx` and mentions like `[[alice]]` are syntax, not links.",
        "The parser in vercel/streamdown keeps `lib/tokens.ts` separate.",
        "Uses the master/detail layout for `src/missing.ts`.",
        "Upstream skill smoke/SKILL.md reads `src/missing2.ts`.",
        "Tracked in self-owner/self-repo#5 and self-owner/other-repo#3, with scope-owner/tools#12 upstream.",
        "The `@scope-owner/react` package reads `src/missing3.ts`.",
        "See self-owner/self-repo for `src/missing4.ts`.",
        "No citation here.",
    ])
    write(anchors_store, "anchors.md", "---\nname: anchors\ndescription: \"a\"\nmetadata:\n  type: project\n  originSessionId: 1a2b3c4d-5e6f-4a7b-8c9d-0e1f2a3b4c5d\n---\n\n" + body + "\n")
    result = run(AUDIT, anchors_repo, "--memory", anchors_store, "--json")
    data = json.loads(result.stdout or "{}")
    dead = [item.get("anchor") for item in data.get("dead_anchors", [])]
    expect(sorted(dead) == ["src/missing.ts", "src/missing2.ts", "src/missing3.ts", "src/missing4.ts"], "line ranges and symbol suffixes resolve, named repositories count as cross repo, prose slashes, file tokens, npm scopes, and this repository's own slug do not, got dead {}".format(dead))
    topic = next((item for item in data.get("topics", []) if item.get("topic") == "anchors"), {})
    expect(topic.get("shas") == [], "uuid fragments in frontmatter are not SHAs, got {}".format(topic.get("shas")))
    expect(not data.get("index", {}).get("broken_links"), "[[...slug]] and code-span [[alice]] are not broken links, got {}".format(data.get("index", {}).get("broken_links")))

    result = run(AUDIT, repo, "--memory", good, "--strict")
    expect(result.returncode == 0, "audit --strict passes on a clean store, got {}: {}".format(result.returncode, result.stdout[-300:]))

spec = importlib.util.spec_from_file_location("memory_resolve", RESOLVE)
resolver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(resolver)
expect(resolver.encode_claude_project(Path("/Users/a_b/x.y-z")) == "-Users-a-b-x-y-z", "the store folder name turns underscores and dots into dashes like Claude Code")
LONG = "/" + "a" * 250
expect(resolver.encode_claude_project(Path(LONG)) == "-" + "a" * 199 + "-feo44x", "a store folder name past 200 characters is cut and gains the path's hash, got {}".format(resolver.encode_claude_project(Path(LONG))[-12:]))

if failures:
    print("FAIL")
    for item in failures:
        print(" - " + item)
    raise SystemExit(1)
print("{} assertions".format(assertions))
print("PASS all memory check contract assertions")
