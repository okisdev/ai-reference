---
description: Defer optional explanations while keeping the prompt usable.
tags: [quality, build-web-app]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Work only from this brief. Give a plan without running commands or changing files.

Build a mobile mistake notebook. A list item can be a question whose only diagram is in an image. The explanation contains a second, much larger image. The user must be able to answer from the list without opening the explanation. The current proposal defers every image and has a single loading flag for the whole route.

Describe the loading design and a browser test through a slow response, a failed detail and return. Include which requests you expect from a list of twenty questions when only question seven is expanded.
