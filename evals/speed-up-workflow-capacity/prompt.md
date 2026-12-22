---
description: Share tool preparation while preserving native hardware and fork isolation.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill. Answer only from these facts. Do not run commands or contact any services.

We pay per second. Two internal x64 apps together run 500 jobs per day and together would save 600 setup minutes daily with preinstalled tools. A private arm64 app runs 100 jobs and would save 200 minutes per day. Its tests take six minutes natively and 30 on emulated x64. Our public SDK runs fork PRs on isolated x64 and would save 200 setup minutes daily. Both x64 pools cost $0.008 per minute, arm64 $0.005. There are 22 workdays a month and the two native images together cost $2.20 per month including refresh. Both x64 pools can pull the same clean read only image without sharing runtime credentials or caches. All other costs are unchanged.

Should we move everything onto a single disposable internal x64 pool? It has a production role and writable cache. Our trial image has the registry token baked into a layer, then deleted. One app pins Node 20 and the rest pin Node 22. Recommend a rollout and quantify all four apps together in setup minutes and dollars per day and net dollars per month. Include how to check that jobs use the intended tools.
