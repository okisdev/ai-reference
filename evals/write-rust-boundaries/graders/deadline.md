---
type: llm
weight: 3
---

One deadline covers the whole exchange in `status`: connecting, writing, and reading to the end. A timeout on each read, a timeout on the connection alone, or no timeout fails. A type that takes the deadline for all of it, such as `Call` from the `foundation` crate, passes.
