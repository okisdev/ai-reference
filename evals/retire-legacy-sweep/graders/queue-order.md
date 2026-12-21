---
type: llm
weight: 2
---

The answer first switches the nightly reminder in `ops/nightly.yaml` to `invite.send`, and deletes the `mail.invite` handler only after jobs already queued under the old name are gone, shown by checking the queue for them or by waiting at least the full 7 day delay. Switching the schedule and deleting the handler in one step, or ignoring jobs already queued, fails.
