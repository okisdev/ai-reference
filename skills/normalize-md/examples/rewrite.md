# A rewrite that clears the bar (illustrative)

The bar: every clause of the old file stays as one rule, moves to a named home, or is dropped for a stated reason. The repository and numbers are invented.

Before, `CLAUDE.md` (excerpt):

````md
# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

Relay is a job queue and worker pool for internal services, written in TypeScript on Node 22 with pnpm. It started in 2024 as a weekend project and now carries 40 services.

## Repository structure

- `apps/api/`: the HTTP API
- `packages/queue/`: the queue implementation

## Rules

- Always run `pnpm test` before committing. In March a hotfix skipped it, release 2.4.1 shipped with a broken lease renewal (#212), and it took two days to trace.
- Write clean, maintainable code and follow best practices.
- Never import from `packages/pool/src` outside `packages/pool`; `architecture.test.ts` asserts the import layering.
- The retry budget is per job, not global, because a global budget lets one failing job starve every other job. We argued about this for weeks (#198).
- Before changing anything under `apps/worker/src/lease/`, run `pnpm --filter worker test:integration`; it needs Docker running and takes about four minutes.
````

Before, `apps/worker/AGENTS.md`, with its Commands section uncommitted:

````md
# worker

## Commands

- `pnpm --filter worker dev`: run the worker against local Redis.
````

After, `AGENTS.md` (the standard's `Editing docs` section follows, copied verbatim):

````md
# relay

Job queue and worker pool for internal services; the README carries the rest.

## Commands

- `pnpm test`: gates every commit.

## Rules

- Keep the retry budget per job, because a global budget lets one failing job starve every other job.
- `architecture.test.ts` asserts that `packages/pool/src` is imported only inside `packages/pool`; when this file and the test disagree, the test wins.

## Where things live

- `apps/worker/AGENTS.md` carries the worker's rules.
````

After, `apps/worker/AGENTS.md`:

````md
# worker

The worker process; the root AGENTS.md still applies.

## Commands

- `pnpm --filter worker dev`: run the worker against local Redis.
- `pnpm --filter worker test:integration`: gates any change under `src/lease/`; needs Docker running and takes about four minutes.
````

Report, as the user reads it:

````
CLAUDE.md retired (214 lines, 11.2 KB). AGENTS.md 41 lines, 2.9 KB against the 8 KB root target; Codex chain 3.1 of 32 KiB at apps/worker; Grok 2,931 of 10,000 characters.
apps/worker/AGENTS.md had uncommitted changes (pending diff: +4 lines, the dev command under a new Commands heading); rewritten on top of it, the user's line kept.
Moved: the lease integration test command to apps/worker/AGENTS.md, because only worker changes need it.
Kept as a pointer: the import layering rule, after reading architecture.test.ts and its assertion on deep imports.
Weighed: `pnpm test` gating every commit (prevents a broken lease renewal shipping; costs 38 s, the median of the last 20 CI runs, on every commit) stays; the lease integration test (about four minutes with Docker) gates only changes under src/lease/, so its cost lands only where its failure can happen.
Dropped: the scaffold preamble (placeholder); the project overview (README carries it); the repository structure list (inventory, ls gives it); the March incident and release 2.4.1 (#212 and git carry it); "write clean, maintainable code" (generic advice); the weeks of debate behind the retry budget (#198 carries it).
Loss check in a fresh subagent: no obligation of the old file is missing from the new files or their destinations. measure.py --strict: clean; that is the command to wire into CI.
````
