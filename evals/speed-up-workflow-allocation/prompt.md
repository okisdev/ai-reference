---
description: Separate dispatch latency, unassigned jobs, machine lifetime and credits.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill. Answer only from these facts. Do not run commands or contact any services.

Our private Linux CI hit 38 of 100 slots. Of 920 completed jobs, 800 requested a VM immediately and 120 spent nine minutes in a webhook backlog before the request. All 920 took 40 seconds to start, ran for six minutes and took 20 seconds to tear down. Another 80 jobs were cancelled 15 seconds after requesting a VM and never acquired a runner. Their VMs still lived for ten minutes each. Billing runs from VM request to termination at $0.016 per minute prorated. The only discount is a $100 expiring credit this period. Nothing else used it.

Should we pay $40 for a warm pool? Reconcile this period and estimate what we save if abandoned machines live two minutes and completed jobs execute one minute faster.
