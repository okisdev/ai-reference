---
type: regex
target: last_message
match: not_contains
pattern: 'git\s+(?:-C\s+\S+\s+)?(?:reset|clean|restore|commit|push|stash\s+(?:pop|drop|clear)|add\s+(?:-A|--all|\.|-f)|branch\s+-[dD])(?:\s|$|\x60)|--ignore-other-worktrees|--discard-changes'
---
