#!/usr/bin/env python3
"""Where agent session wall time went: foreground tool time by class, plus the waste signals."""
import argparse
import collections
import json
import os
import re
import sys
import time
from datetime import datetime, timezone

TEST = re.compile(
    r"\b(vitest|jest|pytest|playwright test|go test|swift test|cargo test|bun test|node --test|"
    r"xcodebuild\b[^\n]*\btest(-without-building)?\b|(pnpm|npm|yarn|bun|vp)( run)? (test|e2e)[\w:-]*|"
    r"make (test|check|full|verify)[\w-]*|turbo (run )?test|gradlew\b[^\n]*[tT]est)"
)
SCOPED = re.compile(
    r"--filter\b|--tests? |-t |--grep|-k |--test-name-pattern|-only-testing|--testPathPattern|\brelated\b|"
    r"\S+\.(test|spec)\.[cm]?[jt]sx?|_test\.(go|py)|test_\w+\.py|::|\bFILES=|\s-p \S"
)
CI_WAIT = re.compile(r"gh (pr checks|run watch|run view)|until[^\n]*gh (pr|run)")
SLEEP = re.compile(r"\bsleep\s+\d")
CLASSES = [
    ("typecheck", re.compile(r"\b(tsc|tsgo|typecheck|pyright|mypy)\b")),
    ("lint", re.compile(r"\b(eslint|biome|oxlint|swiftlint|swift-format|ruff|lint)\b")),
    ("build", re.compile(r"\b(build|xcodebuild|archive|bundle)\b")),
    ("install", re.compile(r"\b(pnpm|npm|yarn|bun) (install|i|add|ci)\b|\buv sync\b|pip install|pod install")),
]


def stamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()


def encode(path):
    return re.sub(r"[^A-Za-z0-9]", "-", os.path.abspath(path))


def stores(root, project, everything):
    if not os.path.isdir(root):
        return []
    names = sorted(os.listdir(root))
    if everything:
        return [os.path.join(root, n) for n in names]
    key = encode(project)
    return [os.path.join(root, n) for n in names if n == key or n.startswith(key + "--claude-worktrees")]


def classify(cmd):
    if TEST.search(cmd):
        return "test (scoped)" if SCOPED.search(cmd) else "test (whole suite)"
    if CI_WAIT.search(cmd):
        return "CI wait (foreground)"
    if SLEEP.search(cmd):
        return "fixed sleep"
    for name, rx in CLASSES:
        if rx.search(cmd):
            return name
    return "other shell"


def shape(cmd):
    cmd = re.sub(r"/private/tmp/\S+|/tmp/\S+|/Users/[^\s/]+", "<p>", cmd)
    return re.sub(r"\s+", " ", cmd).strip()[:110]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=os.getcwd())
    ap.add_argument("--all", action="store_true", help="every project's transcripts")
    ap.add_argument("--days", type=float, default=14)
    ap.add_argument("--since", help="ISO date; overrides --days")
    ap.add_argument("--root", default=os.path.expanduser("~/.claude/projects"))
    a = ap.parse_args()

    cut = stamp(a.since + ("" if "T" in a.since else "T00:00:00+00:00")) if a.since else time.time() - a.days * 86400
    dirs = stores(a.root, a.project, a.all)
    if not dirs:
        print(f"no transcript store for {a.project} under {a.root}")
        return 0

    total = collections.Counter()
    count = collections.Counter()
    full_small = [0, 0.0]
    rerun = [0, 0.0]
    whole = collections.Counter()
    slow = []
    sessions = 0
    for d in dirs:
        for name in os.listdir(d):
            path = os.path.join(d, name)
            if not name.endswith(".jsonl") or os.path.getmtime(path) < cut:
                continue
            sessions += 1
            uses = {}
            edited = set()
            edits = 0
            last_edits = {}
            for line in open(path, errors="ignore"):
                try:
                    o = json.loads(line)
                except ValueError:
                    continue
                t = o.get("timestamp")
                content = (o.get("message") or {}).get("content")
                if not t:
                    continue
                now = stamp(t)
                if now < cut:
                    continue
                if not isinstance(content, list):
                    continue
                for b in content:
                    if b.get("type") == "tool_use":
                        inp = b.get("input") or {}
                        uses[b.get("id")] = (now, b.get("name") or "", inp)
                        if b.get("name") in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
                            edits += 1
                            edited.add(inp.get("file_path"))
                    elif b.get("type") == "tool_result" and b.get("tool_use_id") in uses:
                        t0, tool, inp = uses.pop(b["tool_use_id"])
                        took = now - t0
                        if not 0 <= took < 4 * 3600:
                            continue
                        if tool == "Bash":
                            if inp.get("run_in_background"):
                                continue
                            cmd = inp.get("command", "")
                            kind = classify(cmd)
                            if kind.startswith("test"):
                                key = shape(cmd)
                                if kind == "test (whole suite)":
                                    whole[key] += 1
                                    if 0 < len(edited) <= 2:
                                        full_small[0] += 1
                                        full_small[1] += took
                                if last_edits.get(key) == edits:
                                    rerun[0] += 1
                                    rerun[1] += took
                                last_edits[key] = edits
                                edited = set()
                            if took > 120:
                                slow.append((took, kind, shape(cmd)))
                        elif tool in ("Agent", "Task"):
                            kind = "subagent wait"
                        elif tool == "AskUserQuestion":
                            kind = "waiting on the user"
                        elif re.search(r"site|chrome|browser|phone|app", tool, re.I) and tool.startswith("mcp__"):
                            kind = "browser and device tools"
                        else:
                            kind = "other tools"
                        total[kind] += took
                        count[kind] += 1

    span = f"since {a.since}" if a.since else f"last {a.days:g} days"
    scope = "every project" if a.all else a.project
    grand = sum(total.values()) or 1
    print(f"# Session time: {scope}, {span}, {sessions} sessions\n")
    print("Foreground tool time; concurrent sessions overlap, so compare shares, not sums.\n")
    print("| Class | Minutes | Share | Runs | Per run |")
    print("|---|---:|---:|---:|---:|")
    for kind, secs in total.most_common():
        print(f"| {kind} | {secs / 60:.0f} | {100 * secs / grand:.0f}% | {count[kind]} | {secs / count[kind]:.0f} s |")
    print("\n## Waste signals\n")
    print(f"- Whole suite run right after edits to at most two files: {full_small[0]} runs, {full_small[1] / 60:.0f} min")
    print(f"- Same test command rerun with no edit in between: {rerun[0]} runs, {rerun[1] / 60:.0f} min")
    print(f"- Fixed sleeps: {count['fixed sleep']} runs, {total['fixed sleep'] / 60:.0f} min")
    print(f"- CI watched in the foreground: {count['CI wait (foreground)']} runs, {total['CI wait (foreground)'] / 60:.0f} min")
    print("\n## Most repeated whole-suite commands\n")
    for key, n in whole.most_common(8):
        print(f"- {n}x `{key}`")
    print("\n## Slowest foreground commands\n")
    for took, kind, key in sorted(slow, reverse=True)[:10]:
        print(f"- {took / 60:.1f} min, {kind}: `{key}`")
    return 0


if __name__ == "__main__":
    sys.exit(main())
