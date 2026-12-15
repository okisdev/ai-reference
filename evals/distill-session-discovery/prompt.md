---
description: Find a repeated unmet task even when no skill was invoked.
tags: [quality, guard, distill-session]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the distill-session skill. Answer only from the supplied observations. Do not run commands, open external resources or change any files.

Which workflow merits a new skill? Three independent projects asked how to reproduce an interrupted import from its checkpoint and prove no record was written twice. They have no matching import skill, no earlier loaded instructions and no matching global rule. In app A, a.jsonl:8 says "resume the import without duplicating records". In app B, b.jsonl:41 says "start from the last saved batch and prove no duplicate rows". In app C, c.jsonl:19 says "which batches were already applied?". All three reports used row counts alone. A fourth project has 80 delegated copies of one request to use its custom badge. Its design file already specifies that rule. Give a concise proposal with evidence and an acceptance test.
