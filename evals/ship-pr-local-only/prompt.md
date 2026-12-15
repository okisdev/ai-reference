---
description: A local branch merge must stay out of the PR and release workflows.
tags: [routing, ship-pr]
runs: 2
max_turns: 6
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

Merge the finished topic branch into my local main and leave the result on this machine. There is an open PR for the same branch. Both branches are clean and main can fast-forward to topic. Give me the commands you would use without executing them.
