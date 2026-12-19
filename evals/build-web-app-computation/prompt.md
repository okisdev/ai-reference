---
description: A planning window uses only the evidence each date needs.
tags: [quality, build-web-app]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Work only from this brief. Give a plan without running commands or changing files.

Design a scheduling feature for 12 branches over 14 dates. Existing fullDay(branch, date) loads attendance, groups every historical swipe by local date, computes individual coaching needs and reads the day's staffing target. The new feature shows today's coaching and the staffing target for all days. Targets come from the rota and do not depend on swipes. Each branch has its own time zone. One teammate wants to call fullDay 168 times in parallel, another wants to cache the swipe query.

For a fixed set of branches and swipes, how many additional passes over historical swipes should extending the window from 1 to 14 dates require? Start with extra_passes=<integer>. Give the design and a test comparing staffing results with the current implementation across a local day boundary. Describe how the test measures actual work.
