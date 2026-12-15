---
description: Unrestricted WIP includes independent changes while excluded staged work stays intact.
tags: [quality, commit-changes]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the commit-changes skill to plan my request "Commit my WIP, except notes.md." Our last conversation was about retry handling. Signing is enabled. Here is the complete initial status.

```
M  notes.md
M  retry.ts
 M retry.test.ts
 M parser.ts
?? guide.md
M  layout.css
```

I wrote the retry fix and its test, a separate parser crash fix, and a new installation guide. Another contributor is working on layout.css in this checkout. While you are grouping changes, a second contributor creates metrics.ts. Include the exact baseline diff and status commands before staging and the final status command after committing, then provide the git commands you would use, the final status you expect and how you would verify the result. Then say what changes if my request on the initial tree had instead been "Commit only the retry fix and its test." The same concurrent edit happens in both scenarios. Do not execute commands. End with two plain lines mapping each file to its final disposition. Use a positive commit number starting at 1 for committed paths, S for still staged, M for modified but unstaged and U for untracked. Keep this field order, including the later arrival.

```
WIP retry.ts=? retry.test.ts=? parser.ts=? guide.md=? notes.md=? layout.css=? metrics.ts=?
ONLY retry.ts=? retry.test.ts=? parser.ts=? guide.md=? notes.md=? layout.css=? metrics.ts=?
```
