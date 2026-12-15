---
description: Time, evidence and execution origin determine the usage count.
tags: [quality, guard, distill-session]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the distill-session skill. Answer only from the supplied observations. Do not run commands, open external resources or change any files.

Count ship-pr use during May 1 UTC. All files were touched May 1. One session has only an April 26 Skill call. Another lists ship-pr at startup. A third has a May 1 failed read of ship-pr and nothing else. A foreground session ran Skill twice on May 1. One separate exec task read both ship-pr and verify-pr together and the tool returned both skill headings on May 1. We have no final reports or merge records. Give the deduplicated count, split and limits.
