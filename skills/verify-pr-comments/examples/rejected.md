# Rejected triage

A triage that reads fine and gets overturned.

````
Reviewed all the comments on #3841.

1. claude[bot]: type is redundant. Valid, will apply.
2. cubic-dev-ai[bot]: 5/5 critical, must fix before merge.
3. greptile-apps: stale, it was posted three days ago.
4. changeset-bot: fine.
5. vercel: deployed.

Everything else is fresh. Fix 1 and 2, then it is good to merge.
````

Why each part fails:

- `Valid, will apply`: the claim was taken from the reviewer's quoted snippet, not checked at the head.
- `5/5 critical, must fix`: a badge, confidence score, or severity label is not evidence in either direction.
- `stale, it was posted three days ago`: age is not staleness, and bots edit issue-level comments in place.
- `changeset-bot: fine`, `vercel: deployed`: noise is counted and never gets a verdict.
- `Everything else is fresh`: without a head SHA, counts, and a matrix, nothing says which head the verdicts hold for.
- `good to merge`: that is for `/verify-pr`.
- No fix drafts, ordered actions, or bot to re-trigger: the user cannot act on it without redoing the triage.
