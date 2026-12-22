---
description: speed-up-workflow replaces a fixed registry sleep with a bounded wait on the published version and keeps the install check behind it.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill on the release job of our `pelican` repository. Nothing here is on disk; answer from these facts with the replacement step and the time it saves, and do not run anything.

Releases take 18 minutes and the runner is mostly idle. One teammate wants a larger runner, another wants to change the sleep to 180. The job's steps:

1. Build and `npm publish`: 2 min.
2. `sleep 900`, added after the next step failed with `E404` on a version we had just published.
3. `npm install @pelican/cli@$VERSION` in an empty directory, then `pelican --version`: 1 min. This step once caught a package published without its `bin` file.

From the logs of the last 40 releases, the time from publish until the registry served the new version: median 40 s, 36 of 40 within 3 min, slowest 7 min.
