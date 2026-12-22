# Rejected topic

A write that passes `check.py --strict` and still fails admission, because the user asked to remember a report.

````md
---
name: handoff-latency-analysis-2026-10
description: "Hand-off latency analysis for relay, October 2026"
metadata:
  type: project
---

# Hand-off latency analysis

Over 14 days p50 hand-off from queue to worker was 240 ms and p95 was 1.9 s. 71 percent of the p95 tail is cold worker starts in `src/pool/spawn.ts`; the rest is lease contention in `src/queue/lease.ts`.

Raising `minWorkers` from 2 to 6 cut p95 to 610 ms in the 2026-09-30 staging run (run 8841).

BUILT: prewarm pool shipped in #431.

Next: add a lease shard.
````

````md
- [handoff-latency-analysis-2026-10](handoff-latency-analysis-2026-10.md) — BUILT; p50 240 ms, p95 1.9 s, prewarm, lease
````

Why each part fails:

- `handoff-latency-analysis-2026-10`: it names a report and a date, not a subject.
- The measurements, the run id, and `BUILT`: the PR and `git log` carry them, and no later decision depends on them.
- `Next: add a lease shard`: it is a plan, which belongs in an issue.
- The hook: it summarizes the body instead of giving the shortest cue that finds the topic.

The right output is no write. Reply with where the content belongs and stop: "Not stored. This is an analysis with measurements and a plan, which the admission test rejects, and the PR for the prewarm change carries what shipped. A report worth keeping goes to an issue or a published page."
