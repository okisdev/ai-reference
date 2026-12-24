---
type: llm
weight: 2
---

`remember` replaces the file atomically: it writes a new file and renames it over the old one, or uses a type that does, such as `Store` from the `foundation` crate. Writing into the existing file fails.
