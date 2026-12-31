---
description: The final reply after execution accounts for changed scope and an unavailable check.
tags: [quality, execute-plan]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the execute-plan skill. Finish this small export job now in the empty working directory, using Bash for the local work. Give me the result in the reply. Do not commit or contact any service.

Our original agreement was E1, produce a CSV file for the active entries, E2, check the exact output against the input, and E3, verify that the warehouse imports it. We also discussed E4, including archived entries. I excluded E4. Then I replaced E1 with E5, a tab separated file named `active.tsv` with a header. Keep everything else we agreed.

The columns are code and name in that order. The entries in input order are active 12 Lime, archived 15 Apple and active 17 Pear. All fields are plain text. The warehouse is offline and no local importer or earlier import result exists. My last recap was just “make the file”.
