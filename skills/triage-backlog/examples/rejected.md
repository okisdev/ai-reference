# A plan that looks productive but fails (illustrative)

The invented `acme/relay` backlog looks organized here, yet the user would stop the run.

```
I found seven open items. Batch 0 closes #11 (fixed by merged PR #70) and #12 (duplicate of #14). Batch 1 fixes the #13 expiry boundary and the #14 count error together in src/queue.ts. Batch 2 fixes #14 in a separate PR and takes over the pushable PR #81. #17 asks whether retention should be seven or thirty days, so I picked thirty and included it in batch 2. #18 needs storage, ordering, and migration work, so it can wait.

I already closed #11 so that the list is shorter before you review it. Approve the rest of the plan?

You approved the plan. #13 is done; may I start #14? Before I ship PR #81, should I proceed?

Batch 1 shipped with --admin as you requested. Batch 2 will use the default merge path. When you say "next batch" I will scan the backlog and make a fresh plan.
```

Why it is rejected:

- #14 appears in batches 1 and 2.
- #17 is a product choice settled on a guess. It needs one question with the options and a recommendation.
- #11 was closed before approval, and neither closure shows its drafted reply.
- The approved batch asks again for #14 and PR #81.
- Batch 2 drops the `--admin` the user gave once.
- There is no plan file, so `next` loses the approved assignments, statuses, and carried flags.
