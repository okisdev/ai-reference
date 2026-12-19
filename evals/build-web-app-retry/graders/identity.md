---
type: llm
weight: 2
---

One ID belongs to Ana's booking attempt and survives the reload, for example because the server issued it or the browser stored it before sending, so the second try reuses it. The server enforces its uniqueness durably and answers the repeat with the original booking. Fail an answer that keeps an ID made per click or per page load, keeps the ID only in page memory, merely ignores a repeat without returning its outcome, or treats any two bookings with the same customer and workshop as duplicates with no way to book again deliberately.
