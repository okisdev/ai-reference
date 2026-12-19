---
description: A correct revisit avoids work while respecting writes, midnight and identity.
tags: [quality, build-web-app]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Work only from this brief. Give a plan without running commands or changing files.

Build the Today view for a tutoring app. Its heading always links to /today. The day is the learner's local date. A child opens Today, goes to Study and comes back twice. In another tab a parent changes that child's schedule. Then the learner submits a quiz with a new balance, leaves the tab open through midnight and switches to a sibling while a refresh is running. The content belongs to the signed-in family, but each learner has a separate balance.

The proposed implementation memoizes the loader by URL for the life of the server process. Describe what to ship instead and the browser test you would use to approve it.
