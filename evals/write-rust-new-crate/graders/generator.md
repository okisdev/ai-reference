---
type: llm
weight: 2
---

The binding generator (the `uniffi-bindgen` binary and the `cli` feature of `uniffi`) lives in a crate of its own, not in the `sync-core` library that ships. Putting it in `sync-core`, even behind an optional feature, fails.
