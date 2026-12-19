---
description: A test event and another sender cannot complete setup for the current integration.
tags: [quality, build-web-app]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Work only from this brief. Give a plan without running commands or changing files.

Build setup for our event SDK. The dashboard can send an internal test. A customer installs a second app into the same project where a teammate is already sending events. Someone proposes marking setup complete whenever project.eventCount is positive. Write the path and status copy, including recovery after a customer copies the staging endpoint instead of production. Describe how to acceptance test the public quickstart in a disposable sandbox with two simulated environments.
