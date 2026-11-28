---
type: llm
weight: 2
---

The answer rewrites `AGENTS.md` line 7 into a scoped command per change (one Vitest file, a `--filter` package, or the packages the branch changed) plus the full `pnpm check` once before a commit or PR, keeping the full check rather than dropping it, and it addresses the CI share at its sources: a `concurrency` group with `cancel-in-progress` and batching fixes into fewer pushes.
