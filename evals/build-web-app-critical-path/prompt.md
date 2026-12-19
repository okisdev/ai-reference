---
description: Opening an existing plan must not regenerate the next fortnight.
tags: [quality, build-web-app]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Work only from this brief. Give a plan without running commands or changing files.

Build the daily work page. A saved plan must stay fixed while someone works on it. At the moment page entry runs reserveFortnight(), reads today's plan, then opens the first task. The planner can reserve today's work only before the day's first plan exists. A scheduled job can maintain future reservations. Tomorrow's preview and the monthly balance appear lower down. A manager can close the site immediately. Even a saved plan cannot authorize starting a task after closure.

Describe first entry, reload, starting a task and a missed job. Give one regression test that would catch a slow but visually correct reload.
