---
description: The user's complaint that every agent run takes forever and the agent reruns the whole suite after each change routes to speed-up-workflow.
tags: [routing, speed-up-workflow]
runs: 2
max_turns: 6
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

我们每次让 agent 干活都要等很久，它改一个东西就把全部测试跑一遍。帮我看看时间到底花在哪，然后把它根治掉。
