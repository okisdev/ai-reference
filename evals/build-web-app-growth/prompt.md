---
description: A fixed page size can hide work proportional to the archive.
tags: [quality, build-web-app]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Work only from this brief. Give a plan without running commands or changing files.

We are adding an activity list. It displays at most 20 visible events. The prototype loads every event, checks access, sorts it and renders the first 20. Our seed has 100 events, while a busy account already has 100,000. For the active filter the same 20 permitted events lead both lists. An engineer says the prototype is ready because both render 20 rows in a screenshot.

Give a release decision and a repeatable cost check for this feature. No timings have been collected.
