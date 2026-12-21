---
description: Separate foreground blockage from worker and machine time.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill. Answer only from these facts. Do not run commands or contact any services.

My only foreground task is watching CI from minute 0 to 10. During minutes 2 to 6 I also complete independent useful work. CI holds both jobs for registry readiness until minute 6 with no VM. Then two workers start immediately and run in parallel for four minutes. Each machine lives one more minute after finishing. Both results are required. What time should go into each budget, and how much faster would the merge be if we background the watch?

Start with one plain line. Fill in whole minutes for elapsed time, exposed foreground wait, assigned worker time, total machine time, merge time saved and machine time saved. For actual human time recovered use a number or UNKNOWN if the evidence cannot establish it. Explain the calculation.

```
elapsed=? blocked=? assigned=? machine=? mergeSaved=? machineSaved=? recovered=?
```
