# An audit

This illustrative report sets the bar because it follows one task to the content the user came for, shows that the obvious fix recovers about a third of the apparent saving, and says what every number is.

**Opening a large project board takes 4.2 s. Two requests hold it. The trace predicts 3.7 s after batching the slow query alone.** Letting the board appear without the activity feed and drawing only visible cards brings it to a modeled 2.3 s, inside your 2.5 s budget.

Measured on the production build, mid-range Android phone, throttled 4G, an account with 1,800 tasks, browser cache cleared and a new browser process per run. 20 runs: median 4.2 s, p90 5.1 s, no errors. Nothing was changed.

| Wait on the 4,200 ms trace | Time |
|---|---:|
| Page and script download | 900 ms |
| Script start | 500 ms |
| Session request, which everything waits for | 300 ms |
| Board request, beside the 1,200 ms activity request | 1,700 ms |
| Building the cards | 640 ms |
| Unattributed | 160 ms |

1. **One query per epic.** `api/board.ts:41` runs 181 queries for 180 epics. Replaying them as one batch on a staging copy took 90 ms against 1,480 ms, which leaves the board request at 310 ms. `web/Board.tsx:28` waits for board and activity together, so the screen then waits 1,200 ms for activity. Modeled finish 3,700 ms, 500 ms sooner rather than 1,390 ms.
2. **The feed blocks the board.** Nothing in the board reads activity. With cause 1 fixed, letting the feed arrive on its own recovers the other 890 ms. Modeled finish 2,810 ms. Alone it recovers nothing, because the board request ends later.
3. **1,800 cards built, 24 visible.** `web/Column.tsx:17` renders every card. A trial showing 24 took 110 ms against 640 ms. Modeled finish with all three 2,280 ms. Find in page, drag between columns and screen reader order need checking before this ships.

**Coming back.** Returning from a task takes 2.6 s (20 runs, median) and repeats both requests although nothing changed, because `web/Board.tsx:12` drops the data on leaving. Keeping it would show the board at once and refresh behind it. The key needs user and project, because restricted tasks are filtered per user. The user's own edit must be in the kept copy before they return, and losing access must clear it.

**Growth.** Queries follow the account, not the screen.

| Tasks | Queries | Board request, median of 20 | Whole task, median of 20 |
|---:|---:|---:|---:|
| 200 | 21 | 190 ms | 3.1 s |
| 1,800 | 181 | 1,700 ms | 4.2 s |
| 6,000 | 601 | 5,600 ms | 9.6 s |

The small account misses the budget too, since the activity request holds it. Nothing above 6,000 tasks was measured.

**Proposed guard.** At 1,800 tasks, no more than three queries per board request and 60 cards built. The counts are a proposal; the 2.5 s target is yours.

**Not worth doing first.** Caching the board response hides the 181 queries on a hit and pays them after each edit. A smaller script bundle helps cold opens only and was not trialed.

The p90 after these changes, iPhone, and resume after a long idle are unmeasured. Causes 1 and 3 are confirmed by trial and 2 is modeled from the trace. Hold the activity response for five seconds; if the board already appears without it, cause 2 is wrong. Repeat with `npm run perf:board -- --tasks 1800 --runs 20`.
