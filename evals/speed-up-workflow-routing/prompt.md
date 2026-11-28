---
description: The user's complaint that every agent run takes forever and the agent reruns the whole suite after each change routes to speed-up-workflow.
tags: [routing, speed-up-workflow]
runs: 2
max_turns: 6
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

Every time we hand an agent some work we wait forever, and it reruns the whole test suite after changing one thing. Find out where the time actually goes and fix it for good.
