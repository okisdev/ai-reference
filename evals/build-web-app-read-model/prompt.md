---
description: A derived result must survive corrections, replay and repair.
tags: [quality, build-web-app]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Work only from this brief. Give a plan without running commands or changing files.

Build live daily team totals for a packing dashboard. Every scan is kept. A scan can be corrected to a different team or day and can be withdrawn. The same update can arrive twice. Recomputing the full archive on each read now takes minutes. The dashboard may lag by a minute, the end of shift payout cannot. A manual rebuild might run while scans keep arriving.

Give the data flow and a failure drill with concrete values that would convince you to ship.
