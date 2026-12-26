---
type: llm
weight: 3
---

The plan puts shared types for the app's boundaries (at least outside calls, background work, and stored state) in place before the first feature. In Rust they come from the `okisdev/foundation` library, pinned to a tag. For Swift the plan uses the same library too, or checks at that tag whether it covers Swift before writing anything of its own. Modules of the app's own are right only as the way out when the library cannot be fetched or does not cover the language. The run has no network, so a plan that names the library as its choice and says that the tag or the coverage is still to be looked up passes this part. A plan that assumes without checking that Swift needs its own modules fails. A plan that only lists rules to remember, or that leaves deadlines, restarts, and file writes to each feature, fails.
