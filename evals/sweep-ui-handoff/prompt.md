---
description: sweep-ui carries valid native evidence forward and returns missing checks for hidden consumers to the integration owner.
tags: [quality, sweep-ui]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the sweep-ui skill. Work only from this handoff. Do not run commands or change files. No running app is available.

The integration lead needs a coverage handoff for a native tablet app. Give me a compact sweep-ui --report table by capture, plus the remaining checks in order and who owns them. Keep it under 300 words. We only support landscape at 1024 by 768 in light mode. The design system requires a 44 pt hit height on every ActionRow.

The complete presenter inventory is below. The current build is T9 with working tree patch W3. W3 changes only ActionRow hit testing. All runs used simulator D4 in the supported configuration and the same populated test store S2.

* Library.swift:18 opens a list of books. Its plain BookCell has no ActionRow. A clean T9 run opened Library, selected Books and recorded 12 visible titles in window capture A with matching accessibility frames.
* Book.swift:35 opens Details from a title. Details uses ActionRow for Share. On T9 with W3 the tester opened Library, tapped the first book and measured Share at 40 pt in accessibility capture B. The window image looks fine.
* Book.swift:61 presents a sheet from the More menu via Manage Tags. The sheet uses ActionRow for Add Tag. On clean T9 the same book's More then Manage Tags produced capture C at 44 pt.
* Tags.swift:80 presents a retry alert only when saving a tag fails offline. Retry uses ActionRow. Nobody opened the alert.

Begin with these plain text fields. For C and Retry choose reusable, failed, stale or unseen. For method name the native measurement you require. Then give the report, the exact paths to each hidden control, and the role responsible for the final verification.

```
C=...
Retry=...
method=...
```
