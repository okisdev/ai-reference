# Rejected passes

## A rewrite that only shrinks the file

It starts from the same files as `rewrite.md`.

````md
# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

@AGENTS.md
````

````md
# AGENTS.md

## Rules

- Always run `pnpm test` before committing and never import from `packages/pool/src`; in March a hotfix skipped the tests and release 2.4.1 shipped with a broken lease renewal (#212).
- Write clean, maintainable code and follow best practices.
- `apps/` holds the api and the worker; `packages/` holds the queue and the pool.
````

````
Done. CLAUDE.md slimmed to a stub and the content merged into AGENTS.md (11.2 KB to 3.1 KB). Skipped apps/worker/AGENTS.md: uncommitted changes. Removed the retry budget and lease test rules as too specific.
````

- The `CLAUDE.md` stub: it still switches Claude Code to CLAUDE.md-only loading, and nothing says this repository needs one.
- The first bullet: it holds two rules and an incident. The import rule should be a pointer to `architecture.test.ts`, which asserts it.
- `Removed ... as too specific`: two needed rules left to make the file shorter, and with no dropped list and no loss check nobody would notice.
- `Skipped apps/worker/AGENTS.md`: uncommitted changes are a reason to build on the working copy, not to skip it.

## A maintenance pass that reads as done

````
Maintenance pass. DESIGN.md was 428 bytes over its target: moved the account page bullet into a new src/account/AGENTS.md and dropped two checklist steps that restate Principles 1 and 2 (16,812 to 16,149 bytes). apps/app/README.md (140 KB, 52 agent-facing lines) is product manual prose, so the flags are false positives and it stays. Loss check: nothing important lost. measure.py --strict passes: 41 files, none over a hard cap or a target.
````

- `it stays`: AGENTS.md points at that README, so it is on the agent's path whoever it was written for, and it had grown 18 KB in a week. A growth table would have shown it.
- `a new src/account/AGENTS.md`: it holds a description of one page reworded as rules.
- `dropped two checklist steps`: they left to clear 428 bytes, without a ledger row.
- `nothing important lost`: the brief had told the checker that those two drops were intended.

## A pass that keeps everything

````
Rewrote 39 files (194,555 to 191,050 bytes). Ledger: 334 clauses, 322 kept as written, 12 edited. Every rule kept; make check, its 60 second budget, and the copy freeze rule stay as they were. features/*.md already meet the standard. Loss check found 8 dropped details; all 8 restored. measure.py --strict passes.
````

- `Every rule kept`: no rule has a cost, a failure, or evidence, although no run ever met the budget and the migration behind the copy freeze is over.
- `already meet the standard`: the files were checked for shape, and no claim was checked against the code.
- `all 8 restored`: the ledger had dropped them as descriptions, so they should have stayed dropped.
