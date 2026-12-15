---
name: refactor-repo
description: Refactor, extract, decouple or simplify code, remove duplication and dead code, or review a design to make the next change cheaper.
argument-hint: "[scope] [--code-only|--docs-only]"
---

## Context

Current branch and default base: !`b=$(git symbolic-ref --short refs/remotes/origin/HEAD 2>/dev/null | sed 's|^origin/||'); b=${b:-main}; printf '%s (default base: %s)' "$(git branch --show-current 2>/dev/null || echo unknown)" "$b"`

Dirty status: !`git rev-parse --git-dir >/dev/null 2>&1 && { out=$(git status --short | head -10); echo "${out:-(clean)}"; } || echo "(unable to read status)"`

Release evidence: !`out=$(git tag -l 2>/dev/null | head -3); echo "${out:-(no tags)}"`

Root package.json private field: !`test -f package.json && jq -r '.private // "unset"' package.json 2>/dev/null || echo "(no package.json)"`

## Instructions

**The one rule: make a concrete next change cheaper while preserving behavior.** Show what the same extension costs before and after, including adapters, consumers and tests. A smaller diff alone proves nothing. Open [examples/pass.md](examples/pass.md) before reporting and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. Parse `$ARGUMENTS` for a path or `all`. Default to changes since the default base on a feature branch and the whole repository otherwise. Honor `--code-only` (include relevant tests, leave docs untouched) and `--docs-only` (leave code and tests untouched). Otherwise cover both. Record the starting branch and dirty files.
2. Honor the requested authority throughout. For analysis, review or measurement without edit permission, inspect existing evidence only. Do not edit, create scratch patches, run mutating checks or invoke a specialist that would write. Use supplied trials or comparable historical diffs for counts when available. Otherwise label estimates and describe how to test the proposal. Stop before implementation. Keep each inapplicable step visible as `skip: <reason>`.
3. Size the scope and give a time estimate before a long pass. Run `date` at each step and report any step exceeding twice its estimate.
4. Read the entry points, tests, contracts and nearest precedent before editing. Name one next variation supported by a request, repeated change history or existing parallel implementations. Specify the behavior and checks it must satisfy, including failure paths. Without a credible variation, limit cleanup to proven surplus and claim no extension savings.
5. Draw the module map from jobs, data and callers independently of the folders. Compare it with today's map. When implementations repeat a sequence, separate the shared orchestration from the varying final operation. A future adapter should reuse every common stage, including preparation and error handling. Find hidden coupling in repeated pipelines, copied values, implicit state and call order, and needless coupling where stable code depends on volatile details or carries one caller's parameter. Trace special cases, swallowed errors, retries, waits and disabled tests to the requirement they reveal. Propose the merge, split, move or deletion that addresses the shared cause. Show both maps for any product or public surface decision and proceed only with authorization for that change.
6. Plan compatibility before any edits. Establish release posture from tags, manifests, artifacts and downstream use. For a private package with no version tags or published artifact, plan to remove obsolete internal paths without aliases. Preserve public building blocks, stored data, failover and published contracts, including when release evidence is uncertain. Identify required changesets and migration checks.
7. Measure the baseline before restructuring. For documentation work, use one recurring update across sources, copies and checks. With implementation authorized and within the allowed scope, try the variation in an isolated disposable copy of the starting state, including relevant pending edits. Alternatively use a comparable actual change with its diff and test results. Count distinct files and independent edit sites, breaking out shared policy, adapters, consumers and tests, including new files and zeroes. Record which tests or documentation checks need edits and which checks pass unchanged. Count a file once overall even if it serves several roles.
8. For authorized retirement of legacy compatibility, delegate to `retire-legacy` when installed. Otherwise trace every reader and writer, verify migration and fallback against old inputs, and retain any path still required by consumers or deprecation policy.
9. Remove dead code, unused files and exports, redundant wrappers, unused configuration and comments that explain nothing hidden. Prefer eliminating a whole unnecessary branch or layer. For the riskiest code removal, state the safety fact and prove it by running a test or scratch script importing the shipped path. For documentation removals, check inbound links and surviving instructions. Retain the path if the fact is unproven. Review work authored this session independently in a fresh context when permitted, otherwise recheck it against the original requirements.
10. Search shared packages, UI primitives and utilities first. Name the existing alternative and why it fails before keeping parallel code. Share steps that change together, keeping real variation at the adapters and callers independent of transport details. Match placement, names and idioms to a cited neighboring file. Reject speculative extension points, registries, flags and public APIs without a present caller.
11. Change tests only for behavior touched by the refactor. For separately requested suite pruning or speed work, use `prune-tests` when installed, otherwise measure individual tests and identify a surviving behavior guard for every deletion.
12. Sweep each changed pattern across the scope and account for every site as changed or skipped with a reason. Check serialized strings, wire formats, other languages, generated files and pinned or patched library consumers beyond text matches. Flag out of scope consumers without editing them.
13. Add a changeset for published changes when `.changeset` exists and scope permits, otherwise flag any deferred changeset. Sync authorized docs by replacing false sentences and deleting obsolete material, puffery and decorative prose. In instruction files and docs they require, delete stale descriptions of the tree and keep only rules, commands and pointers current. For broader documentation cleanup use `normalize-md` when installed or apply these rules directly. For repository wide `--docs-only`, inventory every README and doc, remove obsolete files and consolidate survivors into a minimal coherent structure.
14. After authorized edits, repeat the same extension against the refactored state in fresh scratch space or compare matching actual changes. Hold acceptance criteria, scope and counting units fixed. Cite both diffs or inventories and test outcomes. Explain any added work or shifted cost. If evidence differs in scope or is missing, mark savings unverified. Rework or drop abstractions that merely relocate work. On every exit, remove only owned scratch material and verify that no trial code, fixtures or registrations entered the deliverable.
15. After authorized edits, verify the deliverable without the trial using [references/verify-ladder.md](references/verify-ladder.md). Run only authorized rungs within scope, with `set -o pipefail` for piped checks. Report failures and skipped rungs explicitly.
16. Leave changes uncommitted. Lead with the variation and before and after counts, then report scope, release evidence, deletions, simplifications, reuse, safety proof, sweep, skips and verification. Name what the measured variation displaced, where each edit moved and what remained manual. Separate trial-only code and tests from the proposed deliverable even in a read-only review. Use `git diff --shortstat` only as context, separating preexisting changes and untracked files. Close with docs changed, none needed or deferred.

### Rules

- Never weaken or delete failing tests to make verification pass.
- Add no dependencies during the pass.
- Preserve unrelated work and never reset the user's tree to run a comparison.
