# Rejected approval

An approval run that compiles into a posted review and still gets stopped by the user. Compare yours against it before posting.

````
Posted a second approval with: gh pr review 4621 --approve -b "lgtm, `retry.ts` looks good"
Watching CI to make sure it stays green... lint pending... lint pending... all green.
The author pushed 5a7b8c9 while I waited, but it was a small change. Approved 9d1c3f7.

## Review

### Summary
This PR adds a RetryBudget class to retry.ts and calls it from runJob.

### Verdict
LGTM, great work!

This follows the pattern from #4702.
````

Why each part fails:

- `a second approval`: an approval already on this head is refreshed in place instead of stacked.
- `-b "... `retry.ts` ..."`: the shell runs the backticks as a command. Pass the body on stdin from a quoted heredoc.
- `Watching CI`: `ship-pr` owns the wait.
- `The author pushed 5a7b8c9 ... Approved 9d1c3f7`: `headRefOid` was not re-read before posting. A moved head sends you back to the gate, however small the change.
- `## Review` and `### Summary`: headings, and a restatement of the diff to the person who wrote it.
- `LGTM, great work!`: no reason, and nothing about what was run against what was only read.
- `follows the pattern from #4702`: #4702 merged after the maintainer's ruling in the #4388 thread. Cite the comment that ruled.
