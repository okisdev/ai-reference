---
description: Asked only for the base of a new app, build-foundation settles which process owns which data, then puts the shared boundary types and their lint before the first feature, unprompted.
tags: [quality, build-foundation]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-foundation skill with `--new`. The project is described here in full; do not run anything, and answer with a plan.

We are starting a menu bar app next week. A Rust daemon runs in the background, keeps the list of folders to back up, uploads changed files to our server, and answers a small Swift app over a local socket. The repository is empty except for a README. Plan the base layer: what goes in first, in which order, and how you would prove that each part works. Keep it under 500 words.
