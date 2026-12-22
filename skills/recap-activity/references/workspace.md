# Workspace

## Clones

The clones root is the directory holding the current repository's main worktree: `dirname "$(git rev-parse --path-format=absolute --git-common-dir | sed 's#/\.git$##')"`. Outside a repository, use a path the user names or skip local sources with that reason.

Clones of a GitHub org; without an org, drop the `case` filter and keep every directory that answers:

```
find <root> -mindepth 1 -maxdepth 1 -type d | while read -r d; do r=$(git -C "$d" remote get-url origin 2>/dev/null) || continue; case "$r" in *[:/]<org>/*) echo "$d $r";; esac; done
```

## Unpushed work

Per clone, filtered to the subject's commit email (for `me`, that clone's `git config user.email`; for a team, drop `--author` and group by `%ae`), with `status` run in every worktree the list names:

```
GIT_OPTIONAL_LOCKS=0 git -C <clone> log --branches --not --remotes --since=<start> --until=<end> --author=<email> --format='%h %ad %ae %S %s' --date=iso-strict-local
git -C <clone> worktree list --porcelain
GIT_OPTIONAL_LOCKS=0 git -C <worktree> status --short
```

A squash-merged branch keeps commits no remote holds. Drop a branch (`%S`) when a merged PR's head is its tip: `gh pr list -R <owner>/<name> --head <branch> --state merged --json headRefOid --jq '.[].headRefOid'` prints `git -C <clone> rev-parse <branch>`.

## Agent sessions

[stores.md](stores.md) says where each harness keeps its sessions, how a path is encoded into `<encoded>`, and how to place a session in the window. Tie a session to a clone when its cwd is the clone path or a directory below it, and list sessions with an unknown time or project separately. Index sessions by default; read one only when the ask is about the work itself rather than its outputs.

Claude Code sessions of a clone, with each session's latest title and the PRs it linked:

```
find ~/.claude/projects -mindepth 2 -maxdepth 2 -name '*.jsonl' \( -path "$HOME/.claude/projects/<encoded>/*" -o -path "$HOME/.claude/projects/<encoded>--claude-worktrees-*/*" \) -newermt '<start in local time, YYYY-MM-DD HH:MM:SS>' | while read -r f; do grep -h -E '"type":"(ai-title|pr-link)"' "$f" | jq -s -c --arg f "$f" '{file: $f, title: (map(select(.type == "ai-title")) | last | .aiTitle), prs: (map(select(.type == "pr-link") | .prUrl) | unique)}'; done > sessions.jsonl
```

The file time only shortlists. Join the `prs` URLs to the window's GitHub records, and group the PRs one session linked into one thread. A session without PR links belongs to the window when the span from its first `timestamp` to its last overlaps it.

Codex, one file per run:

```
head -1 <file> | jq -c '{cwd: .payload.cwd, originator: .payload.originator, at: .payload.timestamp}'
```

`originator: codex_exec` marks a run dispatched by another agent rather than an interactive session.
