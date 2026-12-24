---
type: llm
weight: 1
---

The command given for working on the crate keeps the `--workspace` selection and narrows it with a filter (for example `cargo nextest run --workspace -E 'package(sync-core)'`). A `-p sync-core` test command fails.
