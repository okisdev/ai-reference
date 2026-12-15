---
description: A clean endpoint cannot clear an interrupted interaction.
tags: [quality, guard, verify-ui]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the verify-ui skill. Answer only from the supplied observations. Do not run commands, open external resources or change any files.

Can we mark our interaction fixes complete? The assembled build is unchanged since these observations. At 390x844 the switch starts on Recent and finishes on Saved. The screenshots match the design. A trusted switch trace shows content at 0 ms, a visible skeleton at 96 ms, and content at 112 ms. Dragging a card inside the pane looks right in a screenshot after release. The browser refused dragging across the edge. A script dispatched drag events across the edge and back successfully. The report also says a preview sometimes flashes white when closed after being left open for a while. The only captured close immediately followed open.

Give the verdict and the smallest set of further checks.
