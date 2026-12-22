# Address review threads

Read this from ship-pr step 4 when the reviewThreads read returns an unresolved thread. Settle every unresolved thread one of three ways, then resolve it.

- **Valid.** Fix it in a follow-up commit, push, and resolve. The commit is already on the PR's timeline, so a reply that only points at it adds nothing.
- **Invalid.** Reply with a short reason, which the diff cannot show, and resolve.
- **Outdated** (`isOutdated` true). Resolve without a reply, because the moved diff speaks for itself.

Judge a bot's nit on its merits: fix one worth fixing, and resolve the rest without a reply. When a long run of bot feedback starts to widen the PR's scope, stop there and merge.

## Commit the fix

- A single-purpose fix commits directly with its paths named, which leaves anything else in the index staged and out of the commit: `git add -- <paths> && git commit -m "<message>" -- <paths>`. Leave the hook output visible. When `git config commit.gpgsign` is true, prove the signature: `git cat-file commit HEAD | grep -c '^gpgsig'` prints 1.
- A fix that spans several purposes goes through `commit-changes`.
- The GitButler path uses `but commit`.

## Reply and resolve

ship-pr makes these writes, because `verify-pr-comments` is read-only.

- **Reply.** Build the body with `printf '%s' "$reply" | jq -Rs '{body: .}'` and pipe it to `gh api repos/$OWNER/$REPO/pulls/<n>/comments/<databaseId>/replies --method POST --input -`. An inline `-f body='...'` breaks on backticks and code. `databaseId` is the REST integer from the reviewThreads nodes.
- **Resolve.** `gh api graphql -f query='mutation($id:ID!){resolveReviewThread(input:{threadId:$id}){thread{isResolved}}}' -f id=<threadId>`. `threadId` is the opaque node id, so pass it with `-f`, not `-F`.

## What a reply says

- Write a comment, code comment, or changeset line only if you would write it had no reviewer flagged the code. Text that only acknowledges feedback is left out.
- Claim only checks that ran on the pushed head, and say when something could not be exercised.
- Leave out any trace of tooling: no generated-by line, session link, or tool trailer.
