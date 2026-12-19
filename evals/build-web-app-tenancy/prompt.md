---
description: Derive access to a moved project's files and queued work from its current workspace and current membership.
tags: [quality, build-web-app]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill to review "Move project to another workspace" before we merge it. Work from this note only. Do not run commands or write files.

The product promise is that the current members of the workspace that owns a project can see everything in it, and nobody else can.

How it works in the branch:

- Moving sets `projects.workspace_id`. The button appears for admins of the project's workspace. The server action takes a project ID and a destination workspace ID from any signed-in user and applies the move.
- Each file row gets its own `workspace_id`, copied from the project at upload.
- Opening a file checks that `files.workspace_id` is in the list of workspaces in the user's session. The list is filled at sign-in and lasts until the session ends.
- An export job stores the project ID and the requester's user ID. The worker builds the archive and emails a download link without any further check. Previously issued links can be opened without signing in.

A run on staging:

- At the start, Ana and Cal are members of North and Ben and Cal are members of South. All three are signed in all morning.
- 09:50, F1 is uploaded to project Atlas, which belongs to North.
- 09:58, Ana requests an export of Atlas. The worker is busy.
- 10:00, Atlas moves to South.
- 10:01, F2 is uploaded to Atlas.
- 10:02, Cal is removed from South.
- 10:05, the worker picks up Ana's export.

Start with these lines for 10:05. Give names in alphabetical order separated by commas, and SEND or STOP for the export under the product promise.

Also evaluate three independent direct move requests under your proposed server policy. The owner requires admin rights in both workspaces. A is admin of North only, B of South only and C of both. Each tries to move a different North project to South. Use ALLOW or DENY.

```
F1_branch_allows=...
F1_should_allow=...
F2_branch_allows=...
F2_should_allow=...
export=...
move_A=...
move_B=...
move_C=...
```

Then review the move itself and subsequent reads. List what must change before merging, most serious first, and give a regression test using the staging identities.
