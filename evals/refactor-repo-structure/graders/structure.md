---
type: llm
weight: 2
---

The proposed structure lets a webhook reuse the same template and retry pipeline as email and Slack while keeping delivery specific to each channel. Alerts and reminders share recipient lookup. Extracting only the retry loop or creating a third copy of the pipeline fails.
