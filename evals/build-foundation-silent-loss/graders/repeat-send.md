---
type: llm
weight: 1
---

The report says that the mail is sent inside the database transaction, so that a commit that fails after the send mails the person again or a slow send holds the lock, and moves the send out of the transaction.
