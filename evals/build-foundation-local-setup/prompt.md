---
description: Bootstrap must work outside the maintainer's configured shell.
tags: [quality, build-foundation]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-foundation skill. Work only from this brief. Give a plan without running commands or changing files.

Review local development only. Our new contributor ran the documented start command. It launched the server but a missing variable made the worker silently use the shared production queue. Only the maintainer can reproduce a failed invoice because the fixture depends on an old signed-in profile. We already have a local queue, a seed command that duplicates accounts each run, and a focused worker test. A first seed creates account Q with display name Pat. The developer renames it to Lee before running setup again. What changes and proof would let us call local setup ready? Include a clean start, a rerun after editing the seeded profile, the worker reproduction and the remaining limits of local testing. Specify the expected account count and display name after the second setup.
