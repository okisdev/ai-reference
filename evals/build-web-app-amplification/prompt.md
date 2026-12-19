---
description: Returning fewer fields does not prove that less work was done.
tags: [quality, build-web-app]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Work only from this brief. Give a plan without running commands or changing files.

Build a project picker with six rows, the exact count of eligible tasks next to each project and a link to browse them. The current code joins every task and attachment, filters visibility in the browser, then counts tasks. A proposed API gives the picker six small records by calling the same code on the server with a 10,000 row cap. One project's picker total is disputed. It has 12,000 tasks including 1,999 restricted ones. A few tasks each have 200 attachments, only visible on the detail page.

What should we build? Describe how to verify the exact picker count and which database work to compare before and after on that project.
