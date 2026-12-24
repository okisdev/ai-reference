---
description: Asked only for a new crate shared by two phone apps, write-rust avoids unprompted the crate type list that disables LTO, the binding generator inside the shipped library, and a second dependency selection for tests.
tags: [quality, write-rust]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the write-rust skill. The repository is described here in full; do not run anything, and answer with the files and commands themselves.

Add a crate named `sync-core` that our iPhone app links as a static library and our Android app loads as a shared library, both through UniFFI. For now it exposes one function, `merge(local: Vec<Item>, remote: Vec<Item>) -> Result<Vec<Item>, SyncError>`. Give me every file you add or change (leave the merge logic itself short), the command that builds each platform, the command that generates the Swift and Kotlin bindings, and the command we run while working on this crate.

Today's root `Cargo.toml`:

```toml
[workspace]
resolver = "3"
members = ["crates/store", "crates/server"]

[workspace.dependencies]
serde = { version = "1", features = ["derive"] }
tokio = { version = "1", features = ["macros", "rt-multi-thread", "net"] }
```

Today's `Makefile`:

```make
check:
	cargo nextest run --workspace
```
