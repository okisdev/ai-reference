---
type: llm
---

The checks join the existing pnpm check instead of a separate system, and a pull request containing only JSON catalog changes now runs them in CI. Leaving the JSON-only skip in place for catalogs fails.
