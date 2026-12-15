#!/usr/bin/env python3
"""Describe a repository and scan it for the foundation gaps a match can find; each finding names its pillar and file:line.

usage: audit.py [path]
It prints the repository's context first (stacks, library signals, instruction files, gate scripts, CI, machine load),
then the findings. Findings are leads for the judgment in SKILL.md, never verdicts: read each one before acting on it.
Tracked and untracked (not ignored) files are both read, so a pass sees its own uncommitted fixes.
"""
import collections
import json
import os
import re
import subprocess
import sys

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
findings = []


def files():
    out = subprocess.run(["git", "-C", root, "ls-files", "-z", "--cached", "--others", "--exclude-standard"], capture_output=True).stdout.decode(errors="ignore")
    return sorted({f for f in out.split("\0") if f and "node_modules/" not in f})


def lines(rel):
    try:
        with open(os.path.join(root, rel), errors="ignore") as handle:
            return handle.read().splitlines()
    except OSError:
        return []


def package(rel):
    try:
        return json.loads("\n".join(lines(rel)))
    except ValueError:
        return {}


def add(pillar, rel, number, text):
    findings.append((pillar, f"{rel}:{number}", text))


tracked = files()
instructions = [f for f in tracked if os.path.basename(f) in ("AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md")]
agent_files = [f for f in instructions if os.path.basename(f) != "CONTRIBUTING.md"]
test_file = re.compile(r"\.(test|spec)\.|(^|/)(test_[^/]*|[^/]*_test)\.py$|(^|/)(__tests__|tests?)/")
scripts = [f for f in tracked if re.search(r"(^|/)(Makefile|justfile|[^/]+\.(sh|bash|zsh|mjs|js|ts|py))$", f) and not test_file.search(f)]
workflows = [f for f in tracked if f.startswith(".github/workflows/") and f.endswith((".yml", ".yaml"))]
packages = [f for f in tracked if os.path.basename(f) == "package.json"]
sources = [f for f in tracked if f.endswith((".swift", ".ts", ".tsx", ".js", ".mjs", ".py", ".rs", ".kt")) and not test_file.search(f)]

# Context for the path, so a session started elsewhere reads this repository's facts.
markers = collections.Counter()
for f in tracked:
    if ".xcodeproj/" in f:
        markers["xcodeproj"] += f.endswith("project.pbxproj")
        continue
    base = os.path.basename(f)
    if re.fullmatch(r"Package\.swift|Cargo\.toml|build\.gradle(\.kts)?|package\.json|pyproject\.toml|wrangler\.(toml|jsonc?)|Dockerfile|app\.json|go\.mod", base):
        markers[base] += 1
gates, signals = [], []
for rel in packages:
    data = package(rel)
    for key, value in (data.get("scripts") or {}).items():
        if re.search(r"check|verify|test|e2e|release|deploy|typecheck|lint|publish", key):
            gates.append(f"{rel} {key}: {value}"[:150])
    deps = {**(data.get("dependencies") or {}), **(data.get("devDependencies") or {})}
    if "electron" in deps:
        signals.append(f"{rel}: electron")
    if "expo" in deps or "react-native" in deps:
        signals.append(f"{rel}: expo or react native")
    if not data.get("private") and (data.get("publishConfig") or data.get("exports") or data.get("files")):
        signals.append(f"{rel}: published package ({data.get('name')})")
for rel in scripts:
    if os.path.basename(rel) == "Makefile":
        gates += [f"{rel} {m}" for m in re.findall(r"^((?:check|verify|test|full|e2e|release|deploy)[\w-]*):", "\n".join(lines(rel)), re.M)]
load = os.getloadavg()[0]
cores = os.cpu_count() or 1
print(f"# Foundation audit: {root}\n")
print("## Context\n")
print("- Stacks: " + (", ".join(f"{k} x{v}" for k, v in markers.most_common()) or "(none)"))
print("- Signals: " + ("; ".join(signals) or "(none)"))
print("- Instruction files: " + (", ".join(instructions) or "(none)"))
print("- Gate entries: " + ("; ".join(gates[:14]) or "(none)"))
print("- CI workflows: " + (", ".join(os.path.basename(w) for w in workflows) or "(none)"))
print(f"- Machine load: {load:.1f} on {cores} cores" + (" (timings now are contaminated; wait or label them)" if load > cores else ""))
print("\n## Findings\n")

# D1 and D8: what the instruction files order an agent to run.
runner = r"(\./)?(make|pnpm|npm|yarn|bun|swift|cargo|go|xcodebuild|pytest|vitest|jest|gradlew|node|uv|python3?|xcrun swift test|turbo|nx|vp|just)\b"
gate = re.compile(r"`" + runner + r"[^`]*(test|check|verify|typecheck|build)[^`]*`", re.I)
per_change = re.compile(r"(every|each|any) (change|edit)|after (substantive |any )?(edits?|changes?)|before calling (a|any) change done|gates every", re.I)
negated = re.compile(r"\b(never|not|instead of|off the per.change|once before)\b", re.I)
timed = re.compile(r"\b\d+(\.\d+)?\s?(ms|s|seconds?)\b")
scoped = re.compile(r"--filter|--test |-p <|--tests? |related|<file>|<pkg>|<crate>|FILES=|BASE=|-only-testing|<Target|<Suite|\.\.\.\[|--plan|--changed|affected|changes? reach|--dir \S*<|<id>", re.I)
has_scoped = False
for rel in instructions:
    for n, line in enumerate(lines(rel), 1):
        if scoped.search(line):
            has_scoped = True
        if gate.search(line) and per_change.search(line) and not scoped.search(line) and not negated.search(line) and not timed.search(line):
            add("D1 scoped checks", rel, n, "orders a whole gate per change; fine only if that gate takes under a minute warm: " + line.strip()[:120])
if instructions and not has_scoped:
    add("D1 scoped checks", instructions[0], 1, "no scoped command named; time the whole gate warm, and under a minute it is its own scoped check")
if not agent_files:
    add("D8 instructions", instructions[0] if instructions else ".", 0, "no AGENTS.md or CLAUDE.md, which agents load on their own; CONTRIBUTING.md alone is not read")

# D1: check scripts that nothing runs.
everything = "\n".join("\n".join(lines(f)) for f in packages + workflows + [s for s in scripts if os.path.basename(s) in ("Makefile", "justfile")] + instructions)
for rel in tracked:
    if re.search(r"(^|/)scripts/(check|verify|lint)[\w-]*\.\w+$", rel) and os.path.basename(rel) not in everything and rel not in everything:
        add("D1 scoped checks", rel, 1, "a check script nothing runs; wire it into the check entry or delete it")

# D3 and D4: devices, waits, and locks in scripts.
device = [
    (re.compile(r"simctl erase"), "D4 device reuse", "erases a simulator; erase only after a failed run"),
    (re.compile(r"\.(sh|py|mjs)\b\S*\s+--erase\b"), "D4 device reuse", "passes --erase on every run; erase only after a failed run"),
    (re.compile(r"-no-snapshot(?!-save)"), "D4 device reuse", "cold boots an emulator; resume from a snapshot"),
    (re.compile(r"avdmanager create"), "D4 device reuse", "creates an AVD; check it is created once, not per run"),
    (re.compile(r"-wipe-data"), "D4 device reuse", "wipes emulator data on a routine path"),
    (re.compile(r"(derivedDataPath|scratch-path|--build-path)\s+\S*(mktemp|tmp|TMPDIR|scratch)", re.I), "D4 device reuse", "builds into a throwaway folder, so every run rebuilds"),
    (re.compile(r"^\s*sleep\s+[0-9]"), "D3 waits", "sleeps a fixed time; wait on the condition"),
    (re.compile(r"defaults write -g|osascript[^\n]*appearance|\bpkill -f\b|\bkillall\b"), "D3 shared machine", "changes machine-wide state or kills by name, which another session's work shares; scope it to what this run started"),
]
for rel in scripts:
    body = lines(rel)
    for n, line in enumerate(body, 1):
        before = "\n".join(body[max(0, n - 21):n - 1])
        for rx, pillar, text in device:
            if not rx.search(line):
                continue
            if pillar == "D3 waits" and re.search(r"\b(until|while|for)\b", before + line):
                continue
            if "erase" in text and re.search(r"\bif\b", "\n".join(body[max(0, n - 4):n])):
                continue
            add(pillar, rel, n, text + ": " + line.strip()[:120])

heavy_targets = []
for rel in scripts:
    if os.path.basename(rel) == "Makefile":
        heavy_targets += [f"{rel}: {m}" for m in re.findall(r"^((?:verify|e2e|full|ui-test)[\w-]*):", "\n".join(lines(rel)), re.M)]
for rel in packages:
    heavy_targets += [f"{rel}: {k}" for k in (package(rel).get("scripts") or {}) if re.match(r"(verify|e2e|test:e2e|full)\b", k)]
lock = re.compile(r"\bflock\b|\blockf\b|mkdir\s+\S*lock|\w_lock\b|lockfile|\.lock['\"]?\)|acquire\(", re.I)
if heavy_targets and not any(lock.search("\n".join(lines(rel))) for rel in scripts):
    add("D3 machine lock", heavy_targets[0].split(":")[0], 1, "no script takes a lock for the heavy gates (" + ", ".join(t.split(": ")[1] for t in heavy_targets[:5]) + "): concurrent agents can run one twice; build tools that lock their own folder (cargo, SwiftPM) serialize already, where the gap is reuse")

# D7: release scripts that do not refuse a dirty or unpushed tree.
for rel in scripts:
    if re.search(r"(^|/)(release|publish|deploy)([-_.][\w-]*)?\.(sh|mjs|js|ts|py)$", rel) and not re.search(r"(^|/)(src|lib)/", rel):
        body = lines(rel)
        if body and not body[0].startswith("#!") and not rel.endswith(".sh"):
            continue
        text = "\n".join(body)
        if not re.search(r"status --porcelain|diff --quiet|diff-index|is.?dirty|uncommitted", text):
            add("D7 release", rel, 1, "release script with no dirty-tree refusal")
        if not re.search(r"\b(test|check|verify|typecheck)\b", text):
            add("D7 release", rel, 1, "release script that runs no verification before it ships")

# D6: CI workflows.
docs = [f for f in tracked if f.endswith((".md", ".mdx")) and os.path.basename(f) not in ("AGENTS.md", "CLAUDE.md", "README.md", "CHANGELOG.md", "CONTRIBUTING.md", "LICENSE.md", "SECURITY.md")]
installs = re.compile(r"\b(pnpm (install|i)\b|npm (ci|install)\b|yarn( install)?\s*$|bun install|pip install|uv sync|bundle install)")
cached = re.compile(r"cache:\s*(?!false\b)['\"]?\w|actions/cache@|cache-dependency-path|save-cache|restore-cache")
gate_names = sorted({g.split(":")[0].split()[-1] for g in gates if re.search(r"\b(test|check|typecheck|lint|verify)\b", g.split(":")[0])})
ci_text = "\n".join("\n".join(lines(w)) for w in workflows if re.search(r"^\s*(push|pull_request)\s*:|^on:[^\n]*\b(push|pull_request)\b", "\n".join(lines(w)), re.M))
if gate_names and not any(re.search(r"\b" + re.escape(g) + r"\b", ci_text) for g in gate_names):
    add("D6 CI", workflows[0] if workflows else ".github/workflows", 0, "no workflow on push or pull request runs the gate (" + ", ".join(gate_names[:4]) + "), so a red gate can sit on the main branch")
for rel in workflows:
    body = lines(rel)
    text = "\n".join(body)
    name = os.path.basename(rel)
    on_pr = re.search(r"^\s*pull_request(_target)?\s*:", text, re.M) or re.search(r"^on:\s*\[?[^\n]*\bpull_request\b(?!_review)", text, re.M)
    if on_pr and not re.search(r"^concurrency:", text, re.M):
        add("D6 CI", rel, 1, "no workflow-level concurrency group: a new push leaves the superseded PR run going")
    release_like = re.search(r"release|changeset|publish|deploy|annotat", name, re.I) or "merge_group" in text
    if on_pr and not release_like and len(docs) >= 5 and not re.search(r"paths(-ignore)?:", text):
        add("D6 CI", rel, 1, f"no path filter with {len(docs)} docs tracked; worth one only if no required check would then wait forever and docs do not feed the job")
    for local in re.findall(r"uses:\s*\./([\w./-]+)", text):
        text += "\n" + "\n".join(lines(os.path.join(local, "action.yml")) + lines(os.path.join(local, "action.yaml")))
    install_line = next((n for n, line in enumerate(body, 1) if installs.search(line)), 0)
    if install_line and not release_like and not cached.search(text):
        disabled = " (cache: false is set)" if re.search(r"cache:\s*false", text) else ""
        add("D6 CI", rel, install_line, "installs dependencies with no dependency cache" + disabled + "; worth one only if the install step's measured time is large")
    if release_like and re.search(r"publish|release", name, re.I) and cached.search(text):
        add("D6 CI", rel, 1, "release workflow restores a dependency cache; a poisoned cache would ship")
    tags = sorted({m.group(1) for m in re.finditer(r"uses:\s*([\w.-]+/[\w.-]+)@([\w.-]+)", text) if not re.fullmatch(r"[0-9a-f]{40}", m.group(2))})
    if tags:
        add("D6 CI", rel, 1, f"{len(tags)} actions pinned to tags, not commits: " + ", ".join(tags[:6]))
    for n, line in enumerate(body, 1):
        cron = re.search(r"cron:\s*['\"]\*/(\d+) ", line)
        if cron and int(cron.group(1)) < 30:
            every = int(cron.group(1))
            add("D6 CI", rel, n, f"scheduled every {every} minutes, {1440 // every} runs a day; check what each run costs")

# Runtime leads a match can find in product source.
interval = re.compile(r"\bsetInterval\(")
runtime = [
    (re.compile(r"repeatForever"), "R3 background work", "an animation that never stops; confirm it stops when hidden or idle"),
    (re.compile(r"TimelineView\(\.animation"), "R3 background work", "redraws every frame; confirm it pauses when nothing changes"),
    (re.compile(r"@(functools\.)?cache\b|lru_cache\(maxsize=None\)"), "R2 storage and memory", "an unbounded cache; confirm its key space is small or give it a size"),
    (interval, "R3 background work", "a repeating timer; confirm it is cleared and paused while hidden"),
    (re.compile(r"\b(?:log(?:ger|ging)?|console|tracing)(?:\.|::)(?:log|debug|info|warn(?:ing)?|error|exception|[deiw])!?\s*\([^;\n]{0,240}\b(?:authorization|password|token|access_token|accessToken|cookie|headers|requestBody|localizedDescription|stackTrace)\b", re.I), "R5 diagnostics", "possibly sensitive log argument; check the field allowlist and redaction before the first sink"),
    (re.compile(r"\b(?:send|upload|share|export)_?(?:logs|diagnostics|support_?bundle|crash_?report)\s*\(", re.I), "R5 diagnostics", "support action candidate; verify local export, cancellation and consent on each platform"),
]
for rel in sources:
    body = lines(rel)
    whole = "\n".join(body)
    for n, line in enumerate(body, 1):
        for rx, pillar, text in runtime:
            if not rx.search(line):
                continue
            if rx is interval and re.search(r"clearInterval|\.unref\(\)", whole):
                continue
            add(pillar, rel, n, text)

order = ["D1", "D3", "D4", "D6", "D7", "D8", "R2", "R3", "R5"]
findings.sort(key=lambda f: (order.index(f[0][:2]) if f[0][:2] in order else 9, f[1]))
if not findings:
    print("No mechanical findings. The pillars a match cannot judge still need the read in SKILL.md.")
for pillar, where, text in findings:
    print(f"- {pillar} | {where} | {text}")
