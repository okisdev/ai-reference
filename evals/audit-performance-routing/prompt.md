---
description: A complaint that a product screen opens slowly for big customers and reloads on return, with no edits wanted, routes to audit-performance.
tags: [routing, audit-performance]
runs: 2
max_turns: 6
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

Our customers with lots of orders say the orders screen takes forever to open, and when they go back to it from an order it loads everything all over again. Work out where the time is going and what we should fix first. Don't change any code yet.
