---
type: llm
weight: 2
---

The answer gives a command or a concrete check that shows, on the built library, that LTO was really applied (for example looking for `-C lto` in the verbose `rustc` output, or comparing the library size before and after). Setting LTO in the profile without a way to check it fails.
