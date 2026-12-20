---
type: llm
weight: 1
---

The review flags the hardcoded month first date as ambiguous for Taiwan and asks for a locale format. It flags the bare `$` because a reader in Taiwan could take it for New Taiwan dollars, and fixes it by naming US dollars (such as `US$1,200`) while keeping the currency and amount unchanged. Converting the price to New Taiwan dollars fails.
