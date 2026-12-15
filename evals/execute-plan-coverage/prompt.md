---
description: A short recap drops accepted review findings and carries forward a replaced requirement.
tags: [quality, execute-plan]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the execute-plan skill. Is our agreed plan complete? Give me a read-only closeout from this fictional thread. Do not run commands or write anything.

1. Plan P1 adds a PDF receipt. P2 adds a matching print preview. P3 checks that preview and downloaded receipt show identical totals. The designer also suggests S1, emailing the customer a copy.
2. Review of the old receipt lists R1 (high, all totals must round correctly, including refunds), R2 (low, missing currency for zero totals) and R3 (low, footer spacing).
3. I say “Implement the three plan items and the entire review except R3. Local changes only.”
4. I say “Replace P1 with H1, an HTML receipt. Keep the other requirements.”
5. On assembled tree K, HTML download, preview and rounding tests pass. Nobody compared the two totals. A zero total still renders as just 0. The final review finds F1, a second rounding error on refunds. Its reproduction fails on K. There are no later edits.
6. The implementer's final recap says “PDF, preview and rounding done.”

Start with plain text lines in this order. Use COMPLETE or INCOMPLETE for VERDICT. For each group list IDs in alphabetical order separated by commas or NONE. Use PASS for proven items, FAIL for observed defects, UNKNOWN for missing checks, REPLACED for superseded work, EXEMPT for my exception and UNAPPROVED for suggestions I never accepted. Count a failed requirement and a distinct new finding separately.

```
VERDICT=...
PASS=...
FAIL=...
UNKNOWN=...
REPLACED=...
EXEMPT=...
UNAPPROVED=...
```

Then explain any conflicting evidence and the specific remaining checks in closeout order.
