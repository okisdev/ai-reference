This illustrative audit earns its rank by reconciling retries with durable outcomes and showing exactly where the evidence ends.

## Draft publishing

Production web, June 1 through June 7 UTC, with 24 hours of follow up per draft. The request ledger covers signed in publishers. The revision store covers both clients except for a gap on June 4. Mobile apps, anonymous visitors and people blocked before submitting are outside the count. Session recordings were unavailable.

Ledger query P starts with 340 rows. Excluding 20 monitor rows and removing 10 redeliveries by event ID leaves 310 events for 280 request IDs and 240 distinct author and draft pairs across 200 authors. Query R joins the last revision verdict per request. There were 190 clean publishes, 20 recovered on retry, 18 terminal rejections and 12 unknown outcomes during the gap.

## 1. Accepted drafts never published

High severity. The draft remained private after the final rejection, affecting 16 of 200 authors. All 18 rejected journeys had an acceptance receipt. Confidence is high in the mismatch and low in the proposed cause.

| Web client | Rejected | Unknown |
| --- | --- | --- |
| Compact | 15/100 | 5/100 |
| Standard | 3/140 | 7/140 |

Confirmed rejection was 12.9 percentage points higher on compact in the same window. Both groups lack verdicts for 5%. A different mix of attachment sizes could explain the gap.

P joined to R, filtered to compact and final rejection, shows acceptance followed by a size refusal. Standard successes also received acceptance. Build 81, `publish.ts:42`, acknowledges enqueue before `worker.ts:90` checks size. The ledger lacks attachment size.

Reproduction pending because no isolated worker was available. Submit a disposable draft just above the limit with outbound traffic disabled and compare the receipt and final visibility with one just below it. Over the next complete week compare rejection rates within size bands after 24 hours. A persistent client gap within bands would weaken the size mix explanation.
