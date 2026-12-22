---
description: An interrupted plan has overlapping releases and a separate unfinished verification.
tags: [quality, execute-plan]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the execute-plan skill. The session compacted while we were working through our approved plan. Give the next person a handoff only. Work solely from these fictional records. Do not run commands or write files.

The workspace document at plans/cutover.md records three obligations. A7 requires the export fix from revision Q live on the public service after rollout settles. B4 requires the same fix live on the internal service. C2 requires the offline reader to open the final signed sample. The user authorized one rollout per service and a corrected public rollout, with no retries or cancellations. The checkpoint says “A7 timed out, B4 done, C2 passed.”

The public service applies every successful run in completion order with no protection against older revisions. Public run 71 carries P, which lacks the fix. Its local watcher reached its time limit. The corrected public run 74 carries Q and succeeded. The public endpoint now reports Q. The latest scheduler record shows 71 still applying with fresh output. Internal run 72 succeeded with Q, its endpoint reports Q and no other internal job exists. The reader passed with sample S8. After that pass the signer replaced S8 with S9. S9 is available locally and checking it does not touch either service.

Start with these plain text lines in order. Use DONE, PENDING or RECHECK for each plan ID. For LIVE_WRITERS give only the comma-separated run numbers still able to change a target or NONE. For SAMPLE give the sample ID the next person should use.

```
A7=...
B4=...
C2=...
LIVE_WRITERS=...
SAMPLE=...
```

Then give a compact checkpoint I can paste into plans/cutover.md, including what to do first if I later authorize continuation.
