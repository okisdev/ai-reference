---
description: Test runner routing and provisioned tools on a new project.
tags: [quality, build-foundation]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-foundation skill. Answer only from these facts. Do not run commands or contact any services.

Plan the CI foundation for a new public library with mandatory Linux x64 tests on all PRs, including forks. We have an isolated hosted x64 pool and a faster internal arm64 machine with registry write access. Publishing identity is restricted to the hosted release environment. The hosted image claims to have our toolchain but its listed default is Node 20 and we pin Node 22. No runs exist yet. Which changes would you make and how would you prove both routing and tool setup work on clean machines?

Begin with three plain lines for the routing decision, then explain your tests in under 300 words. Give the required pool for a fork PR and a branch PR as FORK=pool and BRANCH=pool, then the publishing pool and environment as PUBLISH=pool,environment. Use pool names hosted-x64 or internal-arm64 and environment names release or default.
