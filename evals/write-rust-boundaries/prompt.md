---
description: Asked only for a feature that talks to a daemon, write-rust gives the call one deadline for all of it and tests the peer that never answers, unprompted.
tags: [quality, write-rust]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the write-rust skill. The crate is described here in full; do not run anything, and answer with the files themselves.

`backup-client` is an async Rust library on tokio with no other dependencies. Add `status(socket: &Path)`, which connects to our daemon's Unix socket, sends `status\n`, reads one JSON object until the end of the stream, and returns it. Also add `remember(path: &Path, status: &Status)`, which saves the last status to a file that we show while the daemon is not running. `Status` has the fields `state: String` and `pending: u32`. Include the tests.
