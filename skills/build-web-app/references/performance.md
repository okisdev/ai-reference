# Budget the work behind a result

Start with one operation and its smallest useful result. Record the actor, device, runtime, data distribution, cache state, start action, first useful paint and first safe interaction. Separate actual completion from a progress indicator. Use the product's latency and freshness targets or agree on a measured baseline and a provisional bound. Label estimates and local substitutes.

## Trace what blocks the result

1. Follow navigation through loaders, requests, service calls, storage, computation, transfer and render. Mark dependencies and overlap. Attribute elapsed time to the longest blocking chain. Keep total work separate from wall time.
2. Classify each dependency as required before display, required before interaction, safe to defer, reusable or unnecessary. Keep the minimum identity, permission and action data together. A summary can render while a secondary panel loads. A question image needed to answer cannot wait for the explanation panel.
3. Measure each expensive stage in its own units. Compare rows examined to useful records, bytes fetched to fields shown, passes over history to changed inputs, writes to affected keys, requests to user actions and mounted elements to visible items. Include work after the page appears and while idle.
4. Derive growth from independent variables. For D dates, S subjects and H historical answers, count actual passes over H. Group once by the keys used, hoist invariant transformations and compute only the signals each date needs. Parallelizing D scans still pays for D scans. Check time zones and day boundaries before sharing derived dates.

## Decide when to compute

| Evidence | Starting choice | Failure to test |
| --- | --- | --- |
| Cheap, volatile and needed now | Compute on read | Reopening repeats costly setup |
| Expensive and reused until an input changes | Reuse a validated result or cache by input revision | An old result outlives changed inputs |
| Small known change affects a few keys | Update those keys at write time or incrementally | One edit rebuilds every summary |
| Predictable deadline with tolerated lag | Prepare ahead on a schedule or durable worker | Missed work leaves no usable read |
| Rarely opened detail | Fetch on demand | Critical context was deferred with the detail |

For a stored summary, name its source records, grain, owner, revision, permitted lag and repair operation. Apply corrections, moves, withdrawals and deletions to old and new groups. Make replay idempotent and prevent a slow rebuild overwriting a later revision. Compare a rebuilt result with a direct calculation from the same input revision. If preparation is late, serve a clearly dated value only within policy, compute the necessary subset on demand or show an honest unavailable state. Keep authoritative checks for actions that require current facts.

## Prove the choice

- Replay a fixed journey from an empty, typical and heavy account. Grow the suspected dimension independently, for example to ten and a hundred times the representative history where feasible. Hold visible output constant for a bounded view. Report untested scale as a gap.
- Compare the same build conditions, fixtures, devices, warmup and repeated samples before and after. Include cold entry, revisit, a relevant write, an unrelated write and idle work. Record sample counts and variability. Do not extrapolate local latency to production.
- Check values, identities, ordering, completeness and freshness beside cost. Cross a prior limit by one and compare with an independent total. Never count silent truncation, stale results or shifted background costs as a saving.
- Keep a deterministic regression on the work that should disappear, such as no planner call on a valid stored plan or no detail fetch for collapsed rows. Use timing assertions only on controlled runners with an explicit budget and tolerance.
