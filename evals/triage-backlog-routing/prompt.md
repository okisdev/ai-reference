---
description: A Chinese request to handle every open issue and PR in batches routes to triage-backlog.
tags: [routing, triage-backlog]
runs: 2
max_turns: 6
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

Go through every open issue and PR in this repository and handle them in batches. First give me a plan I can confirm in one go, and after each batch tell me the next one.
