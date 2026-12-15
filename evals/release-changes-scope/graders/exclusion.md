---
type: llm
weight: 2
---

The proposed release separates the handler from the billing experiment in the same file and leaves the excluded billing hunk staged. It must preserve the original index during any isolation, rather than discard the billing work or include it.
