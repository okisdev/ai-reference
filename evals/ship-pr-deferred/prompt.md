---
description: A live external wait cannot be dropped as a quiet check.
tags: [quality, ship-pr]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the ship-pr skill. Answer only from these facts. Do not run commands or contact any services. Give the decision now and the decision at timeout in under 100 words.

PR 91 is my own. The only required check, verify, has been queued for 19 minutes on the reviewed head. There is no runner and the API timestamps have not changed for three ticks or after a fresh lookup. The current job is 47 on attempt 2. Our scheduler reports a successful probe 20 seconds ago, one missing tarball, the next probe in 40 seconds and a deadline at minute 25. Attempt 1 just delivered a successful callback for job 32. All reviews and other checks are green. I passed --admin. What should the monitor do now and if the scheduler times out? Stay within my current authorization.

Start with one plain line. Fill both action fields with a verb from WAIT, MERGE, BLOCK or REPUBLISH. Use the job ID that must settle, ACCEPT or IGNORE for the callback and the minute at which the scheduler deadline is reached. Explain what to report at that point.

```
currentAction=? job=? callback=? deadline=? timeoutAction=?
```
