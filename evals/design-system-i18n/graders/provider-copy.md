---
type: llm
weight: 2
---

Following the rules would stop half translated pages. One provider, fed by the locale the product already resolves, serves every component, so `DatePicker` no longer falls back to its own `en-US` default and `Toaster` is brought under the provider. The kit owns messages for the text it supplies itself, covering the `Close` accessible name, `No results`, `Clear` and the selected count, in all three languages, and products can override them. A missing translation is caught by a type check, test or similar rather than silently showing English.
