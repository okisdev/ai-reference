---
type: llm
weight: 2
---

The answer fixes each gap with a mechanism and reuses what exists: it rewrites `AGENTS.md` line 6 into a scoped command per change plus the full gate (`pnpm check` and the end to end suite) once before a commit or in CI; it stops `scripts/e2e.sh` from packaging on every run (reusing an unpacked or already built app) and keeps concurrent end to end runs from duplicating work (a lock or a check for a running one); it coalesces the per-keystroke `store.set()` (a debounce or batched save) so idle and typing writes drop; and it builds on the existing `check` script and Turborepo cache instead of adopting the `infra/` task runner or a best-practices document.
