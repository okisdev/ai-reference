#!/usr/bin/env python3
"""Describe the Rust in a repository and list the setup gaps a match can find; each finding names its topic and place.

usage: audit.py [path] [--tree]
Findings are leads for the judgment in SKILL.md, never verdicts: read each one before acting on it.
--tree also asks cargo which dependencies a `-p` build compiles again after a `--workspace` build, and whether two crypto
libraries ship. It runs offline, and it runs cargo under the repository's own configuration, so use it on code you trust.
Tracked and untracked (not ignored) files are both read, so a pass sees its own uncommitted fixes.
"""
import collections
import concurrent.futures
import json
import os
import re
import subprocess
import sys

try:
    import tomllib
except ImportError:
    sys.exit("audit.py needs Python 3.11 or newer")

arguments = sys.argv[1:]
want_tree = "--tree" in arguments
paths = [a for a in arguments if not a.startswith("-")]
if len(paths) > 1 or any(a.startswith("-") and a != "--tree" for a in arguments):
    sys.exit("usage: audit.py [path] [--tree]")
top = os.path.abspath(paths[0] if paths else ".")
findings = []


def run(command, cwd, seconds=60):
    try:
        done = subprocess.run(command, cwd=cwd, capture_output=True, timeout=seconds)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return done.stdout.decode(errors="ignore") if done.returncode == 0 else None


def read(rel):
    try:
        with open(os.path.join(top, rel), errors="ignore") as handle:
            return handle.read()
    except OSError:
        return ""


def toml(rel):
    try:
        return tomllib.loads(read(rel))
    except tomllib.TOMLDecodeError as error:
        add("manifest", rel, f"does not parse: {error}")
        return {}


def add(topic, place, text):
    findings.append((topic, place, text))


def join(folder, name):
    return os.path.normpath(os.path.join(folder, name)) if folder else name


listed = run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], top)
if listed is None:
    sys.exit(f"{top} is not a git repository")
tracked = sorted({f for f in listed.split("\0") if f and os.path.isfile(os.path.join(top, f))})
manifests = {f: toml(f) for f in tracked if os.path.basename(f) == "Cargo.toml"}
if not manifests:
    sys.exit(f"no tracked Cargo.toml under {top}")
workspaces = {os.path.dirname(f): f for f, data in manifests.items() if "workspace" in data}


def root_of(manifest):
    home = folder = os.path.dirname(manifest)
    while True:
        if folder in workspaces:
            excluded = (manifests[workspaces[folder]]["workspace"].get("exclude") or []) if folder != home else []
            if not any((home + "/").startswith(os.path.normpath(os.path.join(folder, e)) + "/") for e in excluded):
                return folder
        if not folder:
            return os.path.dirname(manifest)
        folder = os.path.dirname(folder)


members = collections.defaultdict(list)
for f, data in manifests.items():
    if "package" in data:
        members[root_of(f)].append(f)

# Every command the repository runs, with list and variable forms flattened to a plain command line.
runner = re.compile(r"(^|/)(Makefile|[Jj]ustfile|Dockerfile|AGENTS\.md|CLAUDE\.md|CONTRIBUTING\.md|\.?mise\.toml|package\.json|[^/]+\.(sh|bash|zsh|py|mjs|js|ts|rb|kts?|gradle|ya?ml))$")
commands = []
for f in tracked:
    if not runner.search(f):
        continue
    whole = re.sub(r"\\\n((?:.*\\\n)*.*)", lambda m: " " + m[1].replace("\\\n", " ") + "\n" * m[0].count("\n"), read(f))
    for number, line in enumerate(whole.splitlines(), 1):
        plain = re.sub(r"\$[({]CARGO[)}]", "cargo", re.sub(r"[\"',\[\]]+", " ", line))
        for found in re.findall(r"\bcargo\s+(?:\+\S+\s+|-\S+\s+)*(?:build|test|check|clippy|nextest|run|rustc)\b[^|;&`]*", plain):
            commands.append((f"{f}:{number}", re.sub(r"^cargo (?:[+-]\S+ )*", "cargo ", " ".join(found.split()))))


def features(dependency):
    return dependency.get("features", []) if isinstance(dependency, dict) else []


def dependencies(data):
    found = collections.defaultdict(list)
    for table in [data, *(data.get("target") or {}).values()]:
        for name, spec in (table.get("dependencies") or {}).items():
            found[name].append(spec)
    return found


def pinned(f):
    text = read(f)
    if "rust-toolchain" in f:
        return bool(re.search(r'^\s*(?:channel\s*=\s*[\"\'])?(?:nightly-|beta-)?\d', text, re.M))
    if f.endswith(".tool-versions"):
        return bool(re.search(r"^rust\s+(?:nightly-)?\d", text, re.M))
    tool = (toml(f).get("tools") or {}).get("rust")
    tool = tool[0] if isinstance(tool, list) and tool else tool
    return bool(re.match(r"(?:nightly-)?\d", str(tool.get("version", "") if isinstance(tool, dict) else tool or "")))


def optimized(command):
    chosen = re.search(r"--cargo-profile[ =](\S+)" if command.startswith("cargo nextest") else r"--profile[ =](\S+)", command)
    return bool(re.search(r"\s(--release|-r)(\s|$)", command)) or bool(chosen and chosen[1] not in ("dev", "test"))


def tree(folder, *selection):
    out = run(["cargo", "tree", "--offline", "--locked", "--prefix", "none", "-e", "normal,build,dev", "-f", "{p}|{f}", *selection], os.path.join(top, folder))
    if out is None:
        return None
    crates = collections.defaultdict(set)
    for line in out.splitlines():
        crate, bar, enabled = line.replace(" (*)", "").partition("|")
        if bar:
            crates[crate.replace(" (proc-macro)", "")].add(enabled)
    return crates


print(f"# Rust audit: {top}\n")
pins = [f for f in tracked if re.search(r"(^|/)(rust-toolchain(\.toml)?|\.?mise\.toml|\.tool-versions)$", f) and pinned(f)]
if not pins:
    add("toolchain", ".", "no tracked pin of a toolchain version; two versions in one target folder compile everything twice, and a floating one changes the lints")
print("- Toolchain pin: " + (", ".join(pins) or "(none)"))
gated = collections.Counter(a or b for a, b in re.findall(r"target_os\s*=\s*\"(\w+)\"|cfg\((?:not\()?(windows|unix)\b", "\n".join(read(f) for f in tracked if f.endswith(".rs"))))
if gated:
    print("- Platform-gated code: " + ", ".join(f"{name} x{count}" for name, count in gated.most_common()) + "; tests behind each one need a run on that system, here or in CI")

for folder in sorted(members):
    root = workspaces.get(folder) or members[folder][0]
    data = manifests[root]
    place = folder or "."
    profiles = data.get("profile") or {}
    release, dev, test = (profiles.get(name) or {} for name in ("release", "dev", "test"))
    crates = {f: manifests[f] for f in members[folder]}
    rust = [f for f in tracked if f.endswith(".rs") and any(f.startswith(os.path.dirname(m) + "/") or not os.path.dirname(m) for m in crates)]
    locked = re.findall(r'^name = "(.+)"\nversion = "(.+)"', read(join(folder, "Cargo.lock")), re.M)

    print(f"\n## {place}: {len(crates)} crate{'s' * (len(crates) != 1)}, {len(rust)} Rust files, {len(locked)} packages in Cargo.lock")

    ships, bound = False, False
    for f, crate in crates.items():
        here = os.path.dirname(f)
        name = crate["package"].get("name", here)
        lib = crate.get("lib") or {}
        kinds = set(lib.get("crate-type") or lib.get("crate_type") or [])
        native = kinds & {"staticlib", "cdylib"}
        binary = bool(crate.get("bin")) or any(t.startswith(join(here, "src/main.rs")) or t.startswith(join(here, "src/bin/")) for t in tracked)
        library = bool(lib) or join(here, "src/lib.rs") in tracked
        shipped = [c for _, c in commands if library and re.search(r"--crate-type[ =]\S*(staticlib|cdylib)", c)]
        chosen = any(re.search(rf"(-p|--package)[ =]({re.escape(name)}(\s|$)|\$)", c) or f in c or not re.search(r"\s(-p|--package|--manifest-path)\b", c) for c in shipped)
        ships = ships or binary or bool(native) or chosen
        uses = dependencies(crate)
        shared = (data.get("workspace") or {}).get("dependencies") or {}
        enabled = {d: {feature for spec in specs for source in (spec, shared.get(d) if isinstance(spec, dict) and spec.get("workspace") else None) for feature in features(source)} for d, specs in uses.items()}
        bound = bound or bool((native or chosen) and {"uniffi", "pyo3"} & set(uses))
        if native and kinds & {"lib", "rlib"}:
            add("size", f, f"{name} mixes crate types ({', '.join(sorted(kinds))}), so cargo drops LTO for all of them; keep `lib` and choose the shipped type with `cargo rustc --crate-type`")
        if (native or chosen) and enabled.get("uniffi", set()) & {"cli", "bindgen"}:
            add("build", f, f"{name} ships with the uniffi generator's features, so every target compiles the generator; move it to its own crate")
        if "full" in enabled.get("tokio", set()):
            add("build", f, f"{name} enables tokio's `full`; name the features it uses")
        if f != root and crate.get("profile"):
            add("size", f, f"{name} has a [profile] that cargo ignores outside the workspace root")
        if (data.get("workspace") or {}).get("lints") and (crate.get("lints") or {}).get("workspace") is not True:
            add("lint", f, f"{name} does not inherit the workspace lints; add `[lints] workspace = true`")
        binaries = [t for t in tracked if re.fullmatch(re.escape(join(here, "tests")) + r"/[^/]+\.rs", t)]
        if len(binaries) > 3:
            add("test", join(here, "tests"), f"{len(binaries)} test binaries that each link every dependency; merge them under tests/it/main.rs when a rebuild after `touch` spends seconds linking")

    if ships:
        missing = [text for text, ok in (("lto", release.get("lto") not in (None, False, "off")), ("codegen-units = 1", release.get("codegen-units") == 1), ("strip", release.get("strip") not in (None, False, "none"))) if not ok]
        if missing:
            add("size", root, ("no [profile.release]" if not release else "[profile.release] lacks " + ", ".join(missing)) + "; a size limit and measured settings belong here")
        elif release.get("lto") == "thin":
            add("size", root, 'lto = "thin"; compare the stripped size with "fat"')
        if release.get("strip") == "debuginfo":
            add("size", root, 'strip = "debuginfo" ships the symbol table; use "symbols" and archive the debug file')
        if bound and release.get("panic") == "abort":
            add("binding", root, 'panic = "abort" applies to a library behind bindings, so a caught panic becomes a crash of the host')
    if "debug" not in dev:
        add("build", root, 'profile.dev keeps full debug info; `debug = "line-tables-only"` keeps line numbers in backtraces')
    if (test.get("package") or {}).get("*") and (test["package"]["*"] != (dev.get("package") or {}).get("*")):
        add("build", root, "dependency settings under profile.test compile every dependency once for dev and once for tests; put them under profile.dev")
    lints = (data.get("workspace") or {}).get("lints") or data.get("lints")
    if not lints:
        add("lint", root, "no lints table; the workspace has no shared lint level")
    config = next((join(folder, c) for c in ("clippy.toml", ".clippy.toml") if join(folder, c) in tracked), None)
    timer = re.compile(r"\b(?:thread|time)::sleep\(|(?<![\w:.])sleep\(|\btime::interval(?:_at)?\(|(?<![\w:.])interval(?:_at)?\(")
    timers = [(f"{f}:{number}", "interval" in line) for f in rust for number, line in enumerate(read(f).splitlines(), 1) if timer.search(line) and not line.lstrip().startswith("//")]
    if timers and not (config and re.search(r"sleep|interval", read(config))):
        timers.sort(key=lambda t: not t[1])
        shown = ", ".join(place for place, _ in timers[:8]) + (f", and {len(timers) - 8} more" if len(timers) > 8 else "")
        add("timer", root, f"{len(timers)} sleeps and intervals and no clippy ban, intervals first; each is a poll loop, a race in a test, or a delay that deserves a stated reason: {shown}")
    queues = sum(len(re.findall(r"\bunbounded(?:_channel)?(?:::<[^>]*>)?\(", read(f))) for f in rust)
    if queues:
        add("code", root, f"{queues} unbounded channels; check that no client can grow one")
    names = {name for name, _ in locked}
    if {"ring", "aws-lc-sys"} <= names:
        used = run(["cargo", "tree", "--offline", "--locked", "--workspace", "--prefix", "none", "-e", "normal", "-f", "{p}"], os.path.join(top, folder)) if want_tree else None
        here = {name for name in ("ring", "aws-lc-sys") if used and re.search(rf"^{name} v", used, re.M)}
        if used is None or len(here) == 2:
            add("size", join(folder, "Cargo.lock"), "both ring and aws-lc-sys are " + ("in this system's build" if here else "locked") + "; `cargo tree -e normal --target <triple> -i <each>` shows what brings each one into a build")

    target = os.path.join(top, folder, "target")
    if os.path.isdir(target):
        sizes = run(["du", "-sk", target, *(p for p in (os.path.join(target, "debug"), os.path.join(target, "debug", "incremental")) if os.path.isdir(p))], top, 90)
        if sizes:
            parts = [(int(kb) / 1048576, os.path.relpath(path, os.path.join(top, folder))) for kb, path in (line.split("\t", 1) for line in sizes.splitlines())]
            print("- Disk: " + ", ".join(f"{path} {gb:.1f} GB" for gb, path in parts))
            if parts[0][0] > 10:
                add("disk", join(folder, "target"), f"{parts[0][0]:.0f} GB; cap it from the gate")

    if want_tree and len(crates) > 1:
        whole = tree(folder, "--workspace")
        if whole is None:
            print("- Selection: cargo tree failed offline; run `cargo fetch --locked` first")
        else:
            wanted = [crate["package"]["name"] for crate in crates.values()]
            with concurrent.futures.ThreadPoolExecutor(6) as pool:
                alone = dict(zip(wanted, pool.map(lambda name: tree(folder, "-p", name) or {}, wanted)))
            for name, found in alone.items():
                changed = sorted(c.split()[0] for c in found if found[c] != whole.get(c))
                if changed:
                    print(f"- Selection: `-p {name}` gives {len(changed)} of its {len(found)} dependencies other features than `--workspace`: {', '.join(changed[:8])}")

if not any(re.search(r"\bclippy\b", command) for _, command in commands):
    add("lint", ".", "no tracked command runs clippy")
elif not any("clippy" in command and "--all-targets" in command for _, command in commands):
    add("lint", ".", "clippy never runs with --all-targets, so test code is unchecked")
apart = {f for f in {where.rsplit(":", 1)[0] for where, _ in commands} if "CARGO_TARGET_DIR" in read(f)}
pruned = {f for f in {where.rsplit(":", 1)[0] for where, _ in commands} if re.search(r"\bsed\b.*members", read(f))}
debug = [(where, command) for where, command in commands if not optimized(command) and "clippy" not in command and not command.startswith("cargo run") and where.rsplit(":", 1)[0] not in apart]
one = next((c for c in debug if re.search(r"\s(-p|--package)\b", c[1])), None)
every = next((c for c in debug if re.search(r"\s(--workspace|--all)(\s|$)", c[1])), None)
if one and every:
    add("build", one[0], f"development commands mix `-p` with `--workspace` ({every[0]}), so a dependency whose features differ between them compiles once for each; use one selection and filter (`--tree` counts them)")
if any(re.match(r"cargo test\b", command) for _, command in commands) and not any("nextest" in command for _, command in commands):
    add("test", next(where for where, command in commands if command.startswith("cargo test")), "tests run under `cargo test`, where tests share a process and a hang has no limit; references/tests.md says when nextest is worth it")
for where, command in commands:
    if re.match(r"cargo (build|rustc)\b", command) and optimized(command) and not re.search(r"--(locked|frozen)\b", command) and not where.split(":")[0].endswith(".md") and where.rsplit(":", 1)[0] not in pruned:
        add("release", where, "a release build without --locked can ship versions nobody tested: " + command[:90])
    chosen = re.search(r"--target-dir[ =](\S+)", command)
    if not chosen:
        continue
    folder = chosen[1]
    variable = re.fullmatch(r"\$\{?(\w+)\}?", folder)
    if variable:
        assigned = re.search(rf"^\s*(?:export\s+)?{variable[1]}=(\S+)", read(where.rsplit(":", 1)[0]), re.M)
        folder = assigned[1].strip("\"'") if assigned else folder
    own = {os.path.join(top, workspace, "target") for workspace in members} | {join(workspace, "target") for workspace in members}
    if folder.rstrip("/") not in own and not re.fullmatch(r"(\$\{?\w+\}?/|\$\(.*\)/|(\.\.?/)+)?target/?", folder):
        add("disk", where, f"--target-dir {chosen[1]} compiles and stores its own copy of every dependency")

print("\n## Findings\n")
for topic, place, text in sorted(set(findings)):
    print(f"- [{topic}] {place}: {text}")
if not findings:
    print("(none a match can find)")
