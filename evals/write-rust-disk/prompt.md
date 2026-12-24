---
description: Asked for a script that keeps the target folder small, write-rust notices unprompted that a cleanup can delete another session's running tests, and that mixed selections are what fills the folder.
tags: [quality, write-rust]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the write-rust skill. The repository is described here in full; do not run anything, and answer with the files themselves.

`target` is at 117 GB, the second time this month, and 112 GB of that is `target/debug`. Write what we need so that this stops happening. `make check` runs before every commit on a Mac where three or four agent sessions share this checkout.

```make
check:
	cargo clippy --workspace --all-targets -- -D warnings
	cargo test --workspace

check-daemon:
	cargo test -p daemon

check-cli:
	cargo test -p cli

release:
	cargo build --release -p daemon -p cli
```

```toml
[workspace]
resolver = "3"
members = ["crates/daemon", "crates/cli", "crates/protocol", "crates/agent"]

[profile.release]
lto = "fat"
codegen-units = 1
strip = "symbols"
```
