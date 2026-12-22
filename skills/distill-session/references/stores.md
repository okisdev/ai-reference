# Transcript stores

Check which stores exist on each machine, and disclose the ones that are missing or unreadable.

| Harness | Path | Notes |
|---|---|---|
| Claude Code | `~/.claude/projects/<encoded-cwd>/<session-uuid>.jsonl` | `<encoded-cwd>` maps every character that is not an ASCII letter or digit to `-`. A session started in a task worktree (`<repo>/.claude/worktrees/<topic>`) gets its own `<encoded-repo>--claude-worktrees-<topic>` directory, so a repository's transcripts are its directory plus those. Subdirectories hold memory and subagents, not parent turns. |
| Codex | `~/.codex/sessions/YYYY/MM/DD/` and `~/.codex/archived_sessions/` | Match both `.jsonl` and `.jsonl.zst` (Python's `compression.zstd` or a local `zstd` binary). A session may resume after its directory date. Count duplicate copies of one rollout once. |
| Grok | `~/.grok/sessions/<url-encoded-cwd>/<session-uuid>/chat_history.jsonl` | The conversation carries no timestamps; they are in `events.jsonl` in the same directory. |
| Antigravity | `~/.gemini/antigravity*/brain/*/.system_generated/logs/transcript_full.jsonl` | Pair planner tool calls with the file content they returned. Use `created_at`, and omit private model fields. |
| Devin | `~/.local/share/devin/cli/sessions.db` | Open read-only. Join sessions to message nodes by session ID, and keep row IDs for citations. |
| OpenCode | `~/.local/share/opencode/opencode.db` | Open read-only. Inspect the message and part tables and the newer session message layout. Cite the session ID with the message row ID or sequence. |

- Place every event by its own timestamp in one absolute window. File times can shortlist candidates but never place an event, because a file can be touched long after the events in it.
- Exclude this session, evaluations, fixtures, and copies of task output. Count parent sessions, exec jobs, and subagents separately.
- When only `~/.claude/history.jsonl` entries survive for a session, use them to discover requests. Input history alone never shows a missed skill, an outcome, or a correction.
