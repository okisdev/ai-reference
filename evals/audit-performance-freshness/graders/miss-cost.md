---
type: llm
weight: 1
---

The answer tells the user that a visit that misses the cache (the first one, or one after the entry expires or is cleared) still takes about 1.8 s or 1.9 s unless something else changes, and gives a way to remove that cost, such as keeping running totals, aggregating in the store, refreshing in the background or having the worker fill the entry. Claiming every return is instant without this fails.
