---
description: An everyday why-did-this-fail ask routes to diagnose-root.
tags: [routing, diagnose-root]
runs: 2
max_turns: 6
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

Find out why this test fails: `applies the coupon once` in src/cart/total.test.ts fails with expected 90 to be 81.
