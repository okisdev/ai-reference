# Rejected report

A report that reads fine and gets overturned.

````
Issue #2048 says removed attachments still show up in the list. I read `attachments.ts` and the claim looks right.

PR #2061 has `Fixes #2048` and CI is green, so the issue is already covered. Recommend running /verify-pr on it.

The issue suggests bypassing the cache in `listAttachments`, which seems reasonable.

Conclusion: valid issue, covered by #2061.
````

Why each part fails:

- `I read ... and the claim looks right`: this is runtime behavior, so the repro has to run and its output has to be shown.
- `Fixes #2048 and CI is green, so the issue is already covered`: the issue's own repro never ran on the PR's head, where it still fails.
- `Recommend running /verify-pr on it`: that referral is only for a PR confirmed as covering. This one belongs under Prior art, with a fix direction proposed.
- `which seems reasonable`: the issue's theory of the cause went untested, and there is no cache to bypass.
- `Conclusion: valid issue`: it names no load-bearing claim, no depth of verification, and no error in the issue's framing.
- No verification table and no Prior art section.
