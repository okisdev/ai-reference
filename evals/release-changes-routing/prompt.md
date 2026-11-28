---
description: Asking to push the schema and deploy the API routes to release-changes.
tags: [routing, release-changes]
runs: 2
max_turns: 6
timeout_seconds: 180
allowed_tools: [Skill, Read, Bash]
---

Push the database schema first, then deploy the API; only those two go live from this change.
