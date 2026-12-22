# Rejected report

A recap that reads fine and gets overturned by the first count anyone checks. Compare yours against it before posting.

````
Here's a quick summary of what happened last week and yesterday.

You opened around 170 PRs and merged most of them, and reviewed about 170 more. There were 90 failed deployments, mostly builds that were canceled because a newer one superseded them, so nothing to worry about.

Yesterday: I searched GitHub for 2026-10-11 and found no failures. Vercel returned 50 error logs for that day. I redeployed the latest build to confirm it passes now.

Vercel's team API needed a login, so there is nothing there.
````

Why each part fails:

- No heading: `last week` and `yesterday` never become an absolute window, so nobody can tell which days the numbers cover.
- `You opened around 170 PRs` as the whole answer: it never says what the week made, and the number is an estimate.
- `90 failed deployments`: the `state=ERROR` filter also returned BLOCKED deployments, which never built.
- `canceled because a newer one superseded them`: assumed instead of read from the record, which often says monorepo skip.
- `searched GitHub for 2026-10-11`: a bare date is the UTC day, so the search ran over the wrong span.
- `found no failures`: it never looks one window length to each side for the nearest failure.
- `50 error logs`: a round number that matches the query's limit is a cap, not a count.
- `I redeployed the latest build`: the skill changes nothing anywhere, even to confirm a fix.
- `needed a login, so there is nothing there`: a refused store is a gap, never an empty one.
- No links and no coverage list: no claim can be checked.
