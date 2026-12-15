---
description: review-ui judges current measurements against the contract and isolates stale and missing observations.
tags: [quality, review-ui]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the review-ui skill. Work only from this handoff. Do not run commands or change files. No running app is available.

Give me a layout verdict on the invoices and refunds pages. Both audit summaries say zero violations. Is there anything the release owner still needs to check?

The only supported sizes are 1440 by 900 and 390 by 844, light theme only. The design contract requires the amount header and every amount to share a right edge within 1 px. The current build is revision K4 with staged patch P2 and no other edits. P2 changes only the mobile refund amount column. All checks use the same populated staging snapshot S8 after opening the page and sorting by amount. Each capture includes every measured right edge in CSS pixels. Each page contains one amount row. The automatic audit detects clipping and wrapping only.

* /invoices, K4 plus P2, desktop capture I1 shows header 1200 and first amount 1192. Mobile I2 shows both at 366.
* /refunds, clean K4, desktop R1 shows both at 1200. Mobile R2 shows both at 366.

At Invoices.css:48 the first amount has an extra 8 px of inline end padding compared with the header. At Refunds.css:63 P2 replaces a width inside a media query limited to 480 px and below. The desktop rules and all other inputs are identical.
