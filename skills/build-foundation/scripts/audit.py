#!/usr/bin/env python3
"""Describe a repository and scan it for the foundation gaps a match can find; each finding names its pillar and file:line.

usage: audit.py [path] [--sites]
It prints the repository's context first (stacks, library signals, instruction files, gate scripts, CI, machine load),
then the findings. It reads the tags of the foundation library over the network, and says so when it cannot. Findings are leads for the judgment in SKILL.md, never verdicts: read each one before acting on it.
Tracked and untracked (not ignored) files are both read, so a pass sees its own uncommitted fixes.
"""
import collections
import json
import os
import re
import subprocess
import sys

every_site = "--sites" in sys.argv[1:]
root = os.path.abspath(next((a for a in sys.argv[1:] if not a.startswith("--")), "."))
findings = []
read = {}
tree_check = r"status['\"\s,]+--porcelain|diff['\"\s,]+--quiet|diff-index"


def refuses(text):
    """Whether reading the state of the tree can stop what follows. Printing it stops nothing."""
    if re.search(r"diff(-index)?['\"\s,]+--quiet", text):
        return True
    return bool(re.search(tree_check, text) and re.search(r"\bexit\b|\bfail\b|\bthrow\b|\bdie\b|\babort\b|\braise\b|\bassert|(\[|\btest) -[zn]\b", text))


def files():
    out = subprocess.run(["git", "-C", root, "ls-files", "-z", "--cached", "--others", "--exclude-standard"], capture_output=True).stdout.decode(errors="ignore")
    return sorted({f for f in out.split("\0") if f and "node_modules/" not in f})


def lines(rel):
    if rel not in read:
        try:
            with open(os.path.join(root, rel), errors="ignore") as handle:
                read[rel] = handle.read().splitlines()
        except OSError:
            read[rel] = []
    return read[rel]


def package(rel):
    """A package.json with its tables as objects, whatever a damaged one or a fixture holds."""
    try:
        data = json.loads("\n".join(lines(rel)))
    except ValueError:
        return {}
    if not isinstance(data, dict):
        return {}
    tables = {key: data[key] if isinstance(data.get(key), dict) else {} for key in ("scripts", "dependencies", "devDependencies")}
    tables["scripts"] = {key: value for key, value in tables["scripts"].items() if isinstance(value, str)}
    return {**data, **tables}


def add(pillar, rel, number, text):
    findings.append((pillar, f"{rel}:{number}", text))


tracked = files()
instructions = [f for f in tracked if os.path.basename(f) in ("AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md")]
agent_files = [f for f in instructions if os.path.basename(f) != "CONTRIBUTING.md"]
test_file = re.compile(r"\.(test|spec)\.|(^|/)(test_[^/]*|[^/]*_test)\.py$|(^|/)(__tests__|tests?)/")
entry_file = re.compile(r"(^|/)(check|verify|gate)\.(py|sh|mjs|js|ts)$")
scripts = [f for f in tracked if re.search(r"(^|/)(Makefile|justfile|[^/]+\.(sh|bash|zsh|mjs|js|ts|py))$", f) and (not test_file.search(f) or re.search(r"(^|/)(tests?|scripts)/([^/]*/)?(check|verify|gate)\.\w+$", f))]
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

# B1: the foundation library in each language that has sources here.
LIBRARY = "https://github.com/okisdev/foundation"
RUST_LINT = ("std::net::TcpStream::connect", "std::process::Command::new", "tokio::process::Command::new", "std::fs::write", "tokio::spawn")


def releases():
    try:
        out = subprocess.run(["git", "ls-remote", "--tags", LIBRARY], capture_output=True, text=True, timeout=15, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}).stdout
    except (OSError, subprocess.TimeoutExpired):
        return {}
    return {commit: tuple(map(int, version)) for commit, *version in re.findall(r"^([0-9a-f]{40})\s+refs/tags/v(\d+)\.(\d+)\.(\d+)(?:\^\{\})?$", out, re.M)}


def nearest(rel, names):
    folder = os.path.dirname(rel)
    while True:
        for name in names:
            candidate = os.path.join(folder, name)
            if os.path.isfile(os.path.join(root, candidate)):
                return candidate
        if not folder:
            return None
        folder = os.path.dirname(folder)


def dotted(version):
    return ".".join(map(str, version))


named = lambda *bases: [f for f in tracked if os.path.basename(f) in bases]
library_uses = {
    "Rust": (named("Cargo.toml"), r"^\s*foundation(?:\.workspace)?\s*=[^\n]*|^\[[\w.-]*dependencies\.foundation\][^\[]*"),
    "TypeScript": (named("package.json", "pnpm-workspace.yaml"), r"@okisdev/foundation['\"]?\s*:[^\n]*"),
    "Swift": (named("Package.swift", "project.yml") + [f for f in tracked if f.endswith(".pbxproj")], r"okisdev/foundation(?:\.git)?\"?(?:[^)}\n]*\n?){1,5}"),
    "CI": (workflows, r"uses:\s*okisdev/foundation/[^\n]*"),
}
extensions = {"Rust": (".rs",), "TypeScript": (".ts", ".tsx"), "Swift": (".swift",)}
is_library = any(package(rel).get("name") == "@okisdev/foundation" for rel in packages)
known = {} if is_library else releases()
library, adopted = [], {}
for language, (manifests, pattern) in library_uses.items():
    for rel in manifests:
        text = "\n".join(lines(rel))
        for match in re.finditer(pattern, text, re.M):
            commit = re.search(r"\b[0-9a-f]{40}\b", match.group(0))
            version = re.search(r"\d+\.\d+\.\d+", match.group(0))
            number = tuple(map(int, version.group(0).split("."))) if version else None
            adopted.setdefault(language, []).append((rel, text.count("\n", 0, match.start()) + 1, known.get(commit.group(0), number) if commit else number, bool(commit)))
if not is_library:
    latest = max(known.values(), default=None)
    for language, uses in adopted.items():
        versions = sorted({v for _, _, v, _ in uses if v})
        library.append(f"{language} {', '.join(map(dotted, versions)) or ('(a commit of no known release)' if uses[0][3] else '(no version)')}")
        if not versions and not uses[0][3]:
            add("B1 boundaries", uses[0][0], uses[0][1], f"uses foundation in {language} without a version; pin the latest tag")
        for rel, n, version, _ in uses:
            if version and latest and version < latest:
                add("B1 boundaries", rel, n, f"foundation {dotted(version)} in {language} is behind {dotted(latest)}; read its CHANGELOG.md between the two")
        if len(versions) > 1:
            add("B1 boundaries", uses[0][0], uses[0][1], f"{language} names {len(versions)} versions of foundation: " + ", ".join(map(dotted, versions)))
    library.append("latest " + (dotted(latest) if latest else "unknown, the tags could not be read"))
    missing_in = [language for language, suffixes in extensions.items() if language not in adopted and any(f.endswith(suffixes) for f in sources)]
    if missing_in:
        library.append("not used in " + ", ".join(missing_in))
    runs = "\n".join("\n".join(lines(f)) for f in set(packages + workflows + scripts))
    commands = {"Rust": r"\bclippy\b", "TypeScript": r"\boxlint\b[^\n]*--type-aware", "Swift": r"\bswiftlint\b"}
    for language in extensions:
        if language in adopted and not re.search(commands[language], runs):
            add("B1 boundaries", adopted[language][0][0], adopted[language][0][1], f"no script or workflow runs the lint of foundation for {language}")
    for rel, n, *_ in adopted.get("Rust", []):
        text = "\n".join(lines(rel))
        if not re.search(r"^\[package\]", text, re.M):
            continue
        config = nearest(rel, ("clippy.toml", ".clippy.toml"))
        body = "\n".join(line for line in lines(config) if not line.lstrip().startswith("#")) if config else ""
        missing = [path for path in RUST_LINT if path not in body]
        if missing:
            add("B1 boundaries", config or rel, 1 if config else n, f"clippy reads only the nearest clippy.toml, and the one for {rel} does not reject " + ", ".join(missing))
    if "TypeScript" in adopted and not any("@okisdev/foundation/oxlint.json" in "\n".join(lines(f)) for f in tracked if re.search(r"oxlint[^/]*\.(jsonc?|ts)$", f)):
        add("B1 boundaries", adopted["TypeScript"][0][0], adopted["TypeScript"][0][1], "no oxlint configuration extends the one of foundation")
    if "Swift" in adopted and not any(re.search(r"foundation/\S*swiftlint\.yml", "\n".join(lines(f))) for f in tracked if re.search(r"swiftlint[^/]*\.yml$", f)):
        add("B1 boundaries", adopted["Swift"][0][0], adopted["Swift"][0][1], "no SwiftLint configuration names the one of foundation as its parent")
gates[:0] = [rel for rel in scripts if entry_file.search(rel) and re.search(r"(^|/)(tests?|scripts|tools|bin)/", rel, re.I)]

# What a command runs: the scripts it names, and the targets and package scripts it calls.
targets = {}
for rel in scripts:
    if os.path.basename(rel) == "Makefile":
        for m in re.finditer(r"^([\w-]+):(?!=)([^\n]*)\n((?:\t[^\n]*(?:\n|$)|\n(?=\t))*)", "\n".join(line for line in lines(rel) if not re.match(r"\s*(ifn?eq|ifn?def|else|endif)\b", line)) + "\n", re.M):
            targets.setdefault(m.group(1), m.group(2) + "\n" + m.group(3))
for rel in packages:
    for key, value in (package(rel).get("scripts") or {}).items():
        targets.setdefault(key, str(value))
variables = {}
for rel in scripts:
    if os.path.basename(rel) == "Makefile":
        variables.update(re.findall(r"^([A-Z_]+)\s*[:?]?=\s*(.*)$", "\n".join(lines(rel)), re.M))


def fits(word, pattern):
    """Whether a word matches a pattern of make, in which only the first % stands for anything."""
    before, wild, after = pattern.partition("%")
    return len(word) >= len(before + after) and word.startswith(before) and word.endswith(after) if wild else word == pattern


def spelled(name):
    """The value of a Makefile variable, with the filter and prefix functions the lists of targets use."""
    value = variables.get(name, "")
    for _ in range(4):
        value = re.sub(r"\$\(([A-Z_]+)\)", lambda m: variables.get(m.group(1), ""), value)
        value = re.sub(r"\$\(addprefix ([\w-]+),([^()$]*)\)", lambda m: " ".join(m.group(1) + w for w in m.group(2).split()), value)
        value = re.sub(r"\$\(filter ([\w%-]+),([^()$]*)\)", lambda m: " ".join(w for w in m.group(2).split() if fits(w, m.group(1))), value)
    return value


# A gate may live beside the tests it runs, so every file a command can name counts here.
commanded = collections.defaultdict(list)
for rel in tracked:
    if rel.endswith((".sh", ".py", ".mjs", ".js", ".ts")):
        commanded[os.path.basename(rel)].append(rel)


def reached(command, seen=None, depth=0):
    seen = set() if seen is None else seen
    command = re.sub(r"\$\((?!MAKE\b)([A-Z_]+)\)", lambda m: spelled(m.group(1)) or m.group(0), command)
    text = [command]
    if depth > 4:
        return command
    for token in re.findall(r"[\w./$(){}@-]*\.(?:sh|py|mjs|js|ts)\b", command):
        tail = token.split("}")[-1].split(")")[-1].lstrip("./")
        for rel in commanded.get(os.path.basename(tail), ()):
            if tail and rel not in seen and (rel == tail or rel.endswith("/" + tail)):
                seen.add(rel)
                text.append(reached("\n".join(lines(rel)), seen, depth + 1))
    calls = re.findall(r"(?:\bmake|\$\(MAKE\)|\b(?:pnpm|npm|yarn|bun|turbo)(?: run)?)((?:[ \t]+[\w:.=/-]+)+)", command)
    first = command.split("\n", 1)[0] if "\n\t" in command or command.endswith("\n") else ""
    for word in re.findall(r"[\w:-]+", " ".join(calls) + " " + first):
        if word in targets and "target " + word not in seen:
            seen.add("target " + word)
            text.append(reached(targets[word], seen, depth + 1))
    return "\n".join(text)


# B1: calls that decide alone, outside tests and tools. A guard is a word beside the call that shows a decision.
time_guard = re.compile(r"time_?out|deadline|max-time|\.kill\(", re.I)
file_guard = re.compile(r"rename|replace|atomic|\bflag:\s*['\"]wx|move", re.I)
CALLS, PROCESSES, WRITES = "outside calls", "processes", "file writes"
raw_calls = {
    (".rs",): [(CALLS, r"\b(?:Tcp|Unix)Stream::connect\(|\breqwest::(?:get|Client::new)\("), (PROCESSES, r"\bCommand::new\("), (WRITES, r"\bfs::write\(|\bFile::create\(")],
    (".ts", ".tsx", ".js", ".mjs"): [(CALLS, r"(?<![.\w])(?:(?:globalThis|window|self)\.)?fetch(?:Impl)?\((?!\s*\w+\s*[:,)]\s*[^)]*\)\s*[:{])|\bnew WebSocket\(|\baxios[.(]"), (PROCESSES, r"(?<![.\w])(?:spawn|execFile|exec|fork)(?:Sync)?\("), (WRITES, r"\bwriteFile(?:Sync)?\(")],
    (".swift",): [(CALLS, r"(?i:session)(?:\.shared|\([^()]*\))?\.(?:data|bytes|upload|download)\((?:for|from):|\bNWConnection\("), (PROCESSES, r"\bProcess\(\)"), (WRITES, r"\.write\(\s*to:(?!\s*&)")],
    (".kt",): [(CALLS, r"\.openConnection\(|\.newCall\("), (PROCESSES, r"\bProcessBuilder\(|getRuntime\(\)\.exec\("), (WRITES, r"\.write(?:Text|Bytes)\(|\.outputStream\(\)")],
    (".py",): [(CALLS, r"\brequests\.(?:get|post|put|patch|delete|request)\(|\burlopen\(|\bhttpx\.\w+\("), (PROCESSES, r"\bsubprocess\.(?:run|Popen|call|check_\w+)\("), (WRITES, r"\.write_(?:text|bytes)\(")],
}
raw_calls = {suffixes: [(kind, re.compile(pattern)) for kind, pattern in rules] for suffixes, rules in raw_calls.items()}
not_product = re.compile(r"(^|/)((?i:scripts?|tools?|examples?|bench(es|marks?)?|evals?|fixtures?|mocks?|buildSrc|vendor|third_party|dist|out|docs|tests?|androidTest|testing|testkit|rehearsal|e2e)|[^/]*Tests?)/|(^|/)(build\.rs|tests?\.rs|[^/]*\.config\.\w+|[^/]*(Tests?|[_-]tests?|\.gen|\.generated)\.\w+)$")
allowed = re.compile(r"swiftlint:disable|(allow|expect)\(clippy::disallowed|(oxlint|eslint)-disable")


def product_lines(rel):
    """The lines of a file with the test modules of Rust left blank, so that every line keeps its number."""
    body = lines(rel)
    if not rel.endswith(".rs"):
        return body
    body = list(body)
    n = 0
    while n < len(body):
        if body[n].strip() == "#[cfg(test)]":
            start = next((i for i in range(n + 1, len(body)) if body[i].strip() and not body[i].lstrip().startswith(("#[", "//"))), None)
            if start is not None and re.match(r"\s*(pub\S* )?mod \w+ \{", body[start]):
                closing = re.match(r"\s*", body[start]).group(0) + "}"
                end = start if body[start].rstrip().endswith("}") else next((i for i in range(start + 1, len(body)) if re.sub(r"\s*//.*$", "", body[i]).rstrip() == closing), len(body) - 1)
                body[n:end + 1] = [""] * (end + 1 - n)
                n = end
        n += 1
    return body


sites = collections.defaultdict(list)
if not is_library:
    for rel in sources + [f for f in tracked if f.endswith(".kt") and f not in sources and not test_file.search(f)]:
        if not_product.search(rel) or (rel.endswith((".js", ".mjs")) and "src/" not in rel):
            continue
        rules = next((r for suffixes, r in raw_calls.items() if rel.endswith(suffixes)), [])
        body = product_lines(rel)
        whole = "\n".join(body)
        for n, line in enumerate(body, 1):
            if line.lstrip().startswith(("//", "*", "#", "/*")):
                continue
            for kind, rx in rules:
                if not rx.search(line) or allowed.search("\n".join(body[max(0, n - 4):n])):
                    continue
                if kind == PROCESSES and rel.endswith((".ts", ".tsx", ".js", ".mjs")) and "child_process" not in whole:
                    continue
                guard = file_guard if kind == WRITES else time_guard
                sites[kind].append((bool(guard.search("\n".join(body[max(0, n - 13):n + 18]))), rel, n))
    for kind, found in sites.items():
        bare = [s for s in found if not s[0]]
        shown = bare or found
        per_file = list({rel: (rel, n) for _, rel, n in reversed(shown)}.values())[::-1]
        what = "atomic replacement" if kind == WRITES else "deadline"
        add("B1 boundaries", *per_file[0], f"{len(found)} raw {kind} in {len({s[1] for s in found})} files, {len(bare)} with no {what} in sight" + (": also " + ", ".join(f"{r}:{n}" for r, n in per_file[1:6]) if per_file[1:] else "") + (f", and {len(per_file) - 6} more files" if len(per_file) > 6 else ""))
load = os.getloadavg()[0]
cores = os.cpu_count() or 1
print(f"# Foundation audit: {root}\n")
print("## Context\n")
print("- Stacks: " + (", ".join(f"{k} x{v}" for k, v in markers.most_common()) or "(none)"))
print("- Signals: " + ("; ".join(signals) or "(none)"))
print("- Instruction files: " + (", ".join(instructions) or "(none)"))
print("- Gate entries: " + ("; ".join(gates[:14]) or "(none)"))
print("- CI workflows: " + (", ".join(os.path.basename(w) for w in workflows) or "(none)"))
print("- Foundation library: " + ("this repository" if is_library else "; ".join(library)))
print(f"- Machine load: {load:.1f} on {cores} cores" + (" (timings now are contaminated; wait or label them)" if load > cores else ""))
print("\n## Findings\n")

# D1 and D8: what the instruction files order an agent to run.
runner = r"(\./)?(make|pnpm|npm|yarn|bun|swift|cargo|go|xcodebuild|pytest|vitest|jest|gradlew|node|uv|python3?|xcrun swift test|turbo|nx|vp|just)\b"
gate = re.compile(r"`" + runner + r"[^`]*(test|check|verify|typecheck|build)[^`]*`", re.I)
per_change = re.compile(r"(every|each|any) (change|edit)|after (substantive |any )?(edits?|changes?)|before calling (a|any) change done|gates every", re.I)
negated = re.compile(r"\b(never|not|instead of|off the per.change|once before)\b", re.I)
timed = re.compile(r"\b\d+(\.\d+)?\s?(ms|s|seconds?)\b")
scoped = re.compile(r"--filter|--test |-p <|--tests? |related|<file>|<pkg>|<crate>|FILES=|BASE=|-only-testing|<Target|<Suite|\.\.\.\[|--plan|--changed|affected|changes? reach|--dir \S*<|<id>|(?:-C|--dir) \S+ test\b|discover -s ", re.I)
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
    if re.search(r"(^|/)scripts/(check|verify|lint)[\w-]*\.\w+$", rel) and os.path.basename(rel) not in everything and not any(os.path.basename(rel) in "\n".join(lines(f)) for f in tracked if f != rel and f.endswith((".sh", ".mjs", ".js", ".ts", ".py", ".json", ".yml", ".yaml"))):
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
        if re.match(r"\s*(//|\*|/\*|#(?!!))", line):
            continue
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
for rel in [f for f in packages if not test_file.search(f)]:
    heavy_targets += [f"{rel}: {k}" for k in (package(rel).get("scripts") or {}) if re.match(r"(verify|e2e|test:e2e|full)\b", k)]
lock = re.compile(r"\bflock\b|\blockf\b|mkdir\s+\S*lock|\w_lock\b|lockfile|\.lock['\"]?\)|acquire\(", re.I)
unlocked = [t for t in heavy_targets if not lock.search(reached(targets.get(t.split(": ")[1], "")))]
if unlocked:
    add("D3 machine lock", unlocked[0].split(":")[0], 1, "no lock in what these heavy gates run (" + ", ".join(t.split(": ")[1] for t in unlocked[:5]) + "): concurrent agents can run one twice; build tools that lock their own folder (cargo, SwiftPM) serialize already, where the gap is reuse")

# D7: release scripts that do not refuse a dirty or unpushed tree.
for rel in scripts:
    if re.search(r"(^|/)(release|publish|deploy)([-_.][\w-]*)?\.(sh|mjs|js|ts|py)$", rel) and not re.search(r"(^|/)(src|lib)/", rel):
        body = lines(rel)
        if body and not body[0].startswith("#!") and not rel.endswith(".sh"):
            continue
        text = "\n".join(body)
        if not re.search(r"\b(put|upload|deploy|publish|push|promote|notarytool|exportArchive|scp|rsync|ssh|curl|docker|make_latest)\b", re.sub(r"(?m)^\s*(#|//).*$|\b(echo|printf) (\"[^\"\n]*\"|'[^'\n]*'|[^&|;\n\"'])*", "", text)):
            continue
        # A guard of its own counts once for each call. A script that only reads the state for a cache key is no guard, and neither is one whose failure the caller ignores.
        heeds = not rel.endswith(".sh") or re.search(r"\bset -\w*e|\|\|\s*(exit|fail)", text)
        for token in [] if not heeds else re.findall(r"[\w./-]*(?:release|tree|clean)[\w-]*\.(?:sh|mjs|js|ts|py)\b", text):
            for guard in commanded.get(os.path.basename(token), ()):
                if guard != rel:
                    text += "\n" + "\n".join(lines(guard))
        if not refuses(text):
            add("D7 release", rel, 1, "release script with no dirty-tree refusal")
        if not re.search(r"\b(test|check|verify|typecheck)\b", text):
            add("D7 release", rel, 1, "release script that runs no verification before it ships")

        if len(re.findall(tree_check, text)) == 1 and re.search(r"\bbuild|package|archive", text) and not re.search(r"git['\"\s,]+(worktree|archive|clone)", text):
            add("D7 release", rel, 1, "reads the state of the tree once; confirm that an edit during the build cannot reach the artifact")
provider = re.compile(r"\b(wrangler|cf|vercel|netlify|flyctl|fly|sst|serverless|firebase|gcloud)\b[^&|;\n]*\bdeploy\b|\bvercel --prod\b")
deploys = [(rel, key) for rel in packages for key, value in (package(rel).get("scripts") or {}).items() if provider.search(str(value))]
for rel, key in deploys:
    if not refuses(reached(package(rel)["scripts"][key])):
        n = next((i for i, line in enumerate(lines(rel), 1) if f'"{key}"' in line), 1)
        add("D7 release", rel, n, f"`{key}` deploys straight from the working tree; nothing refuses a dirty tree or a pending migration")
for rel in named("wrangler.toml", "wrangler.json", "wrangler.jsonc", "cloudflare.config.ts"):
    if not_product.search(os.path.dirname(rel) + "/"):
        continue
    if not deploys and not provider.search("\n".join("\n".join(lines(f)) for f in scripts + workflows)):
        add("D7 release", rel, 1, "a service with no deploy command in the repository; look for the steps in prose")
        break

# D6: CI workflows.
docs = [f for f in tracked if f.endswith((".md", ".mdx")) and os.path.basename(f) not in ("AGENTS.md", "CLAUDE.md", "README.md", "CHANGELOG.md", "CONTRIBUTING.md", "LICENSE.md", "SECURITY.md")]
installs = re.compile(r"\b(pnpm (install|i)\b|npm (ci|install)\b|yarn( install)?\s*$|bun install|pip install|uv sync|bundle install)")
cached = re.compile(r"cache:\s*(?!false\b)['\"]?\w|actions/cache@|cache-dependency-path|save-cache|restore-cache")
gate_names = sorted({g.split(":")[0].split()[-1] for g in gates if re.search(r"\b(test|check|typecheck|lint|verify)\b", g.split(":")[0])})
ci_text = "\n".join("\n".join(lines(w)) for w in workflows if re.search(r"^\s*(push|pull_request)\s*:|^on:[^\n]*\b(push|pull_request)\b", "\n".join(lines(w)), re.M))
if gate_names and not any(re.search(r"\b" + re.escape(g) + r"\b", ci_text) for g in gate_names):
    add("D6 CI", workflows[0] if workflows else ".github/workflows", 0, "no workflow on push or pull request runs the gate (" + ", ".join(gate_names[:4]) + "), so a red gate can sit on the main branch")
platforms = {
    "Swift": (r"Tests/.*\.swift$", r"\bswift test|\btest-without-building|xcodebuild[^\n]*\btest\b"),
    "Kotlin": (r"/(androidTest|test)/.*\.kt$", r"gradlew?\b[^\n]*(\btest|[a-z]Test|:?\bcheck\b)"),
    "Rust": (r"(^|/)tests/.*\.rs$", r"\bcargo (\S+ )*(test|nextest)"),
    "Python": (r"(^|/)(test_[^/]*|[^/]*_test)\.py$", r"pytest|unittest|\btox\b|\bnox\b|python3? \S*test_"),
}
if ci_text:
    ci_runs = reached(ci_text)
    for platform, (suites, command) in platforms.items():
        count = sum(bool(re.search(suites, f)) for f in tracked)
        if count and not re.search(command, ci_runs):
            add("D6 CI", workflows[0], 1, f"{count} {platform} test files, and no workflow on push or pull request was seen to run them")
savings = []
for rel in workflows:
    body = lines(rel)
    jobs, job = {}, None
    for n, line in enumerate(body[next((i for i, line in enumerate(body) if re.match(r"jobs:", line)), len(body)) + 1:], 1):
        if re.match(r"\S", line) and not line.startswith("#"):
            break
        started = re.match(r"  ([\w-]+):\s*(#.*)?$", line)
        if started:
            job = started.group(1)
            jobs[job] = False
        elif job and re.match(r"    (timeout-minutes|uses):", line):
            jobs[job] = True
    open_ended = [name for name, bounded in jobs.items() if not bounded]
    if open_ended:
        add("D6 CI", rel, 1, "no time limit on " + ", ".join(open_ended[:6]) + "; a hung job runs for hours")
    text = "\n".join(body)
    name = os.path.basename(rel)
    calls_only = bool(jobs) and not re.search(r"^\s*steps:", text, re.M)
    on_pr = not calls_only and re.search(r"^\s*pull_request(_target)?\s*:", text, re.M) or not calls_only and re.search(r"^on:\s*\[?[^\n]*\bpull_request\b(?!_review)", text, re.M)
    if on_pr and not re.search(r"^concurrency:", text, re.M):
        savings.append(f"{rel} has no concurrency group")
    release_like = re.search(r"release|changeset|publish|deploy|annotat", name, re.I) or "merge_group" in text
    if on_pr and not release_like and len(docs) >= 5 and not re.search(r"paths(-ignore)?:", text):
        savings.append(f"{rel} has no path filter, with {len(docs)} docs")
    for local in re.findall(r"uses:\s*\./([\w./-]+)", text):
        text += "\n" + "\n".join(lines(os.path.join(local, "action.yml")) + lines(os.path.join(local, "action.yaml")))
    install_line = next((n for n, line in enumerate(body, 1) if installs.search(line)), 0)
    if install_line and not release_like and not cached.search(text):
        disabled = " (cache: false is set)" if re.search(r"cache:\s*false", text) else ""
        savings.append(f"{rel}:{install_line} installs without a cache{disabled}")
    if release_like and re.search(r"publish|release", name, re.I) and cached.search(text):
        add("D6 CI", rel, 1, "release workflow restores a dependency cache; a poisoned cache would ship")
    tags = sorted({m.group(1) for m in re.finditer(r"uses:\s*([\w-][\w.-]*/[\w./-]+)@([\w.-]+)", text) if not re.fullmatch(r"[0-9a-f]{40}", m.group(2))})
    if tags:
        add("D6 CI", rel, 1, f"{len(tags)} actions pinned to tags, not commits: " + ", ".join(tags[:6]))
    for n, line in enumerate(body, 1):
        cron = re.search(r"cron:\s*['\"]\*/(\d+) ", line)
        if cron and int(cron.group(1)) < 30:
            every = int(cron.group(1))
            add("D6 CI", rel, n, f"scheduled every {every} minutes, {1440 // every} runs a day; check what each run costs")

if savings:
    add("D6 CI", workflows[0], 1, "possible savings, worth nothing until `gh run list` and the step times show the cost: " + "; ".join(savings[:6]))

# D8: an agent that loads only AGENTS.md must find the commands.
if agent_files:
    text = "\n".join("\n".join(lines(f)) for f in agent_files)
    if not re.search(r"`[^`\n]*" + runner, text) and not re.search(r"```[\s\S]*?" + runner, text):
        guide = next((f for f in instructions if f.endswith("CONTRIBUTING.md")), None)
        add("D8 instructions", agent_files[0], 1, "names no command to run" + (f"; {guide} has them and is not loaded on its own" if guide and "CONTRIBUTING" not in text else ""))

# R4 and R5: leads that need a read of a whole file.
for rel in sources:
    if not_product.search(rel):
        continue
    text = "\n".join(product_lines(rel))
    if re.search(r"\buser_version\b", text):
        area = [f for f in sources if f.split("/")[:2] == rel.split("/")[:2]]
        if not any(re.search(r"migrat|\bALTER TABLE\b", f + "\n".join(lines(f)), re.I) for f in area):
            add("R4 stored data", rel, next(i for i, line in enumerate(lines(rel), 1) if "user_version" in line), "reads a schema version, and nothing beside it migrates; see what the next version does to the data of someone who updates")
unversioned = [f for f in tracked if f.endswith((".ts", ".rs", ".swift", ".kt", ".py", ".sql")) and not not_product.search(f) and not test_file.search(f) and re.search(r"CREATE TABLE IF NOT EXISTS", "\n".join(lines(f)), re.I)]
for area in sorted({tuple(f.split("/")[:2]) for f in unversioned}):
    beside = [f for f in tracked if tuple(f.split("/")[:2]) == area]
    if not any(re.search(r"migrat|user_version|schema_version|ALTER TABLE", f + "\n".join(lines(f)), re.I) for f in beside if f.endswith((".ts", ".js", ".rs", ".swift", ".kt", ".py", ".sql", ".json"))):
        first = next(f for f in unversioned if tuple(f.split("/")[:2]) == area)
        n = next(i for i, line in enumerate(lines(first), 1) if re.search(r"CREATE TABLE IF NOT EXISTS", line, re.I))
        add("R4 stored data", first, n, "creates its tables only when they are missing and has no version; a new column never reaches those who have the table")
exports = [f for f in sources if re.search(r"diagnos(e|tics?)|support_?(bundle|report)", os.path.basename(f), re.I) and not not_product.search(f) and re.search(r"zip|tar\b|archive|bundle|export|copy", "\n".join(product_lines(f)), re.I)]
if exports:
    add("R5 diagnostics", exports[0], 1, "looks like a support export; plant a marked secret in the configuration and in a log, and search the saved file" + (": also " + ", ".join(exports[1:4]) if exports[1:] else ""))


def without_text(line):
    """Drops what a string says and keeps what it inserts and the key it looks up."""
    def kept(m):
        if re.search(r"(?:[\w)\]]|\?\.)\s*\[\s*$", line[max(0, m.start() - 12):m.start()]):
            return m.group(0)
        return "'" + " ".join(a or b for a, b in re.findall(r"\\\((.*)\)|\$?\{([^}]*)\}", m.group(0))) + "'"
    return re.sub(r"\"(?:[^\"\\\n]|\\.)*\"|'(?:[^'\\\n]|\\.)*'|`[^`\n]*`", kept, line)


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
            if not rx.search(line) or (pillar == "R5 diagnostics" and not rx.search(without_text(line))):
                continue
            if pillar == "R3 background work" and rx is not interval and re.search(r"paused:", "\n".join(body[n - 1:n + 3])):
                continue
            if rx is interval and re.search(r"clearInterval|\.unref\(\)", whole):
                continue
            add(pillar, rel, n, text)

order = ["B1", "D1", "D3", "D4", "D6", "D7", "D8", "R2", "R3", "R4", "R5"]
findings.sort(key=lambda f: (order.index(f[0][:2]) if f[0][:2] in order else 9, f[1]))
if not findings:
    print("No mechanical findings. The pillars a match cannot judge still need the read in SKILL.md.")
grouped = {}
for pillar, where, text in findings:
    grouped.setdefault((pillar, text), []).append(where)
for (pillar, text), places in grouped.items():
    more = f" ({len(places)} places: also {', '.join(places[1:4])}{', and more' if len(places) > 4 else ''})" if len(places) > 1 else ""
    print(f"- {pillar} | {places[0]} | {text}{more}")
if every_site:
    print("\n## Raw calls\n")
    for kind, found in sites.items():
        for guarded, rel, n in sorted(found):
            print(f"- {kind} | {rel}:{n} | " + ("a decision is near" if guarded else "no decision in sight"))
