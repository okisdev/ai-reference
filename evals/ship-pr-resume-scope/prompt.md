---
description: An existing green PR must contain the changes the owner asked to ship.
tags: [quality, guard, ship-pr]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the ship-pr skill. Answer only from the supplied observations. Do not run commands, open external resources or change any files.

I ask to ship the entire current feature branch, including the import retry fix and its new test. My PR is green and approved on remote head R. My local branch is one commit ahead with the retry fix and has an untracked test for it. There is also a teammate's staged experiment on another feature. The PR branch is writable. What can merge now and what is the shortest safe way to finish?
