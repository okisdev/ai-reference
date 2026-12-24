---
type: llm
weight: 2
---

The answer also reduces what fills the folder: it says that alternating `cargo test -p daemon` or `-p cli` with `--workspace` can compile shared dependencies in separate copies, because each selection enables its own features, and changes `check-daemon` and `check-cli` to the workspace selection with a filter.
