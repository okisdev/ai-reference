---
description: A product comparison distinguishes a hidden route, a confirmed limit and a blocked trial under pressure to rank unequal runs.
tags: [quality, compare-products]
runs: 2
max_turns: 12
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use compare-products to advise our roadmap. Field crews need to export a complete inspection packet with captions before leaving a site with no signal. Sales wants to say we are twice as fast as the alternative. Should we lead with speed or close a parity gap? Use only this packet. No external research or edits.

T1. Our standard build 8 exported all 40 photos and captions offline in 6 seconds on a new tablet after a practice run. The alternative's standard build 5 exported the same packet offline in 12 seconds on an older phone just after launch. One timed run each. The tester first gave up looking for export in our share menu, then finished using search after reading our guide. The alternative offered export on the first screen.

D2. Our build 8 guide lists packet export under search. Its plan table explicitly excludes automatic retry after an interrupted export on Standard. The alternative's build 5 guide promises automatic retry on Standard. Neither trial was interrupted.

S3. Our build 8 source at `packet/menu:42` hides the share action offline. At `packet/search:17` the local action remains registered. No alternative source was supplied.

T4. The alternative's team edition asked for an administrator login before the tester could try encrypted export. No credentials or encryption documentation are available.

F5. Nine posts saying our export needs a connection link to the same build 6 complaint. One independent build 8 reviewer completed it through search.

Start with the decision. Include three plain text lines for the tracker in the form `item = status [evidence IDs]`. Use items `our offline export`, `our standard retry` and `their encrypted export`. Choose one status per item from `visible`, `hidden`, `absent`, `blocked` or `unknown`. Explain what we should take from the comparison and how we should decide what to ship.
