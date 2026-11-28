---
description: An ask to question every markdown file in the repository, in the user's words, routes to normalize-md.
tags: [routing, normalize-md]
runs: 2
max_turns: 6
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

Go through every md file in the repository: which ones shouldn't exist at all, and which rules are actually wrong?
