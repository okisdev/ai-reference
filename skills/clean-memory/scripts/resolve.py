#!/usr/bin/env python3

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
HOME_ROOT = HOME.resolve()
PROJECTS = HOME / ".claude" / "projects"
WIKI = HOME / ".gode" / "wiki"
BACKUPS = HOME / ".local" / "state" / "clean-memory"


def encode_claude_project(path: Path) -> str:
    text = str(path.resolve())
    key = "".join(ch if ch.isascii() and ch.isalnum() else "-" for ch in text)
    if len(key) <= 200:
        return key
    units = text.encode("utf-16-le")
    value = 0
    for index in range(0, len(units), 2):
        value = (value * 31 + int.from_bytes(units[index:index + 2], "little")) & 0xFFFFFFFF
    if value >= 0x80000000:
        value = 0x100000000 - value
    digits = ""
    while value:
        value, digit = divmod(value, 36)
        digits = "0123456789abcdefghijklmnopqrstuvwxyz"[digit] + digits
    return f"{key[:200]}-{digits or '0'}"


def git(cwd: Path, *args: str) -> str | None:
    try:
        proc = subprocess.run(
            ["git", *args],
            cwd=cwd,
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError:
        return None
    if proc.returncode != 0:
        return None
    return proc.stdout.strip() or None


def main_worktree(cwd: Path) -> Path:
    porcelain = git(cwd, "worktree", "list", "--porcelain")
    if porcelain:
        for line in porcelain.splitlines():
            if line.startswith("worktree "):
                return Path(line.split(" ", 1)[1]).resolve()
    common = git(cwd, "rev-parse", "--git-common-dir")
    if common:
        common_path = Path(common)
        if not common_path.is_absolute():
            common_path = (cwd / common_path).resolve()
        if common_path.name == ".git":
            return common_path.parent
    top = git(cwd, "rev-parse", "--show-toplevel")
    if top:
        return Path(top).resolve()
    return cwd.resolve()


def workspace() -> Path:
    return Path(os.environ.get("GROK_WORKSPACE_ROOT") or os.getcwd())


def is_wiki(directory: Path) -> bool:
    return directory.name == "Memory" and directory.parent.parent.parts[-2:] == (".gode", "wiki")


def is_store(directory: Path) -> bool:
    return is_wiki(directory) or (
        directory.name == "memory" and directory.parent.parent.parts[-2:] == (".claude", "projects")
    )


def topic_fields(lines: list[str], directory: Path) -> dict[str, str]:
    values = {}
    metadata = False
    child_indent = None
    wiki = is_wiki(directory)
    for line in lines:
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        if not indent:
            metadata = bool(re.fullmatch(r"metadata\s*:\s*", line))
            child_indent = None
        elif metadata and child_indent is None:
            child_indent = indent
        match = re.fullmatch(r"\s*(name|description|type|modified|verified)\s*:\s*(.*?)\s*", line)
        if not match:
            continue
        key, value = match.groups()
        value = value.strip("\"'").strip()
        if not indent and (key in {"name", "description"} or wiki):
            values[key] = value
            if key == "type":
                values["type_field"] = "type"
        elif metadata and indent == child_indent and key in {"type", "modified", "verified"}:
            if not wiki or key not in values:
                values[key] = value
    return values


def backups_for(root: Path) -> Path:
    return BACKUPS / encode_claude_project(root)


def resolve(cwd: Path) -> dict[str, object]:
    cwd = cwd.resolve()
    git_root = main_worktree(cwd)
    candidates: list[Path] = []
    if git_root != cwd:
        candidates.append(git_root)
    here = cwd
    while True:
        candidates.append(here)
        if here == HOME_ROOT or here.parent == here:
            break
        here = here.parent

    key = encode_claude_project(git_root)
    first_write = WIKI / key / "Memory"
    if not first_write.parent.is_dir():
        first_write = PROJECTS / key / "memory"
    tried: list[str] = []
    for candidate in dict.fromkeys(candidates):
        if candidate == HOME_ROOT and cwd != HOME_ROOT:
            continue
        key = encode_claude_project(candidate)
        for directory in (WIKI / key / "Memory", PROJECTS / key / "memory"):
            tried.append(str(directory))
            if (directory / "MEMORY.md").is_file():
                return {
                    "cwd": str(cwd),
                    "root": str(candidate),
                    "dir": str(directory),
                    "index": str(directory / "MEMORY.md"),
                    "exists": True,
                }

    return {
        "cwd": str(cwd),
        "root": str(git_root),
        "dir": str(first_write),
        "index": str(first_write / "MEMORY.md"),
        "exists": False,
        "tried": tried,
    }


def main() -> int:
    as_json = False
    cwd = workspace()
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in {"--json", "-j"}:
            as_json = True
            i += 1
        elif arg in {"--cwd", "-C"}:
            if i + 1 >= len(args):
                print("resolve.py: --cwd needs a path", file=sys.stderr)
                return 2
            cwd = Path(args[i + 1])
            i += 2
        elif not arg.startswith("-"):
            cwd = Path(arg)
            i += 1
        else:
            print(f"resolve.py: unknown flag {arg}", file=sys.stderr)
            return 2

    info = resolve(cwd)
    if as_json:
        print(json.dumps(info, ensure_ascii=False))
        return 0
    if info["exists"]:
        print(f"dir {info['dir']}")
        print(f"index {info['index']}")
        print(f"root {info['root']}")
        print(f"backups {backups_for(Path(info['root']))}")
    else:
        print(f"missing {info['dir']}")
        print(f"root {info['root']}")
        if is_wiki(Path(info["dir"])):
            print("use the workspace memory or wiki tool for the first write, then resolve again")
        else:
            print("with a shared service, use its project memory tool and resolve again")
            print("for standalone Claude, create MEMORY.md here on first write")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
