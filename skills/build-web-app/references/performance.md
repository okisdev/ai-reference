# Budget the work behind a result

## Trace what blocks the result

- Classify each dependency as required before display, required before interaction, safe to defer, reusable, or unnecessary. A summary can render while a secondary panel loads, but an image needed to answer a question cannot wait for the explanation panel.
- Compare the work needed with the work done in its own units, such as rows examined against useful records and passes over history against changed inputs. Include the work after the page appears and while it is idle.
- Derive growth from independent variables. For D dates, S subjects, and H historical answers, count the actual passes over H. Group once by the keys used, and compute only the signals each date needs. Running D scans in parallel still pays for D scans. Check time zones and day boundaries before sharing derived dates.

## Decide when to compute

| Evidence | Starting choice | Failure to test |
| --- | --- | --- |
| Cheap, volatile and needed now | Compute on read | Reopening repeats costly setup |
| Expensive and reused until an input changes | Reuse a validated result or cache by input revision | An old result outlives changed inputs |
| Small known change affects a few keys | Update those keys at write time or incrementally | One edit rebuilds every summary |
| Predictable deadline with tolerated lag | Prepare ahead on a schedule or durable worker | Missed work leaves no usable read |
| Rarely opened detail | Fetch on demand | Critical context was deferred with the detail |

For a stored summary:

- Name its source records, grain, revision, permitted lag, and repair operation.
- Apply corrections, moves, withdrawals, and deletions to both the old and the new group. Make replay idempotent, and prevent a slow rebuild from overwriting a later revision.
- Compare a rebuilt result with a direct calculation from the same input revision.
- If preparation is late, serve a clearly dated value only within policy, compute the necessary subset on demand, or show an honest unavailable state. Actions that require current facts never read the summary.

## Prove the choice

- Grow the suspected dimension on its own, for example to ten and a hundred times the representative history, while the visible output stays the same. Report untested scale as a gap.
- Compare identities, ordering, and totals beside cost, and cross a prior limit by one. Never count silent truncation, stale results, or work shifted to the background as a saving.
- Keep a deterministic check on the work that should disappear, such as no planner call on a valid stored plan or no detail fetch for collapsed rows.
