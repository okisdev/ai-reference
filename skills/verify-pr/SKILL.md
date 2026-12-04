---
name: verify-pr
description: Verify a GitHub PR against its stated goal and the surrounding codebase, judging whether it should exist at all before correctness, tests, conventions, and side effects.
argument-hint: "<pr-number-or-url> [--since <sha>]"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
Default branch: !`out=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); echo "${out:-main}"`
Current branch: !`git branch --show-current 2>/dev/null || echo "(not a git repository)"`

## Instructions

**The one rule: necessity gates everything.** A clean PR that should not exist is a close, not a merge, and a fix that quiets the reported symptom while its cause stays reachable is a push back, not a pass. The bar is a report a maintainer could post as their own review, every claim pinned to `file:line` or a command and its result: open the closer of [examples/merge.md](examples/merge.md) and [examples/push-back.md](examples/push-back.md) before writing, and check the draft against [examples/rejected.md](examples/rejected.md).

Verify the PR multi-dimensionally (claim-driven and necessity-driven, not opinion-driven like generic `/review`; for issue verification use `/verify-issue`, for comment triage use `/verify-pr-comments`). Execute immediately without asking. Judge two things, in order:

1. **Should this PR exist at all?** Necessity and authenticity: is the problem real, is the value already delivered elsewhere, does it duplicate existing code or another PR, and does its description honestly match what it ships? A flawless PR can still not warrant merging; necessity gates the verdict (seen: claim-only reviews passed redundant PRs before necessity became the gate).
2. **Does it achieve what it claims?** Correctness, tests, conventions, side effects.

### Process

1. **Fetch PR state** (the leading positional of `$ARGUMENTS` is a PR number like `4020` or a full GitHub PR URL): `gh pr view <num> --json number,title,body,headRefName,baseRefName,headRefOid,baseRefOid,mergeable,mergeStateStatus,statusCheckRollup,reviews,comments,additions,deletions,files`, then `gh pr diff <num>` for the patch on a first pass (a `--since` pass fetches the delta instead, below). Parse the body for linked issues (`Closes #X`, `Fixes #X`, bare `#XXXX` references). When `gh` cannot reach GitHub, read the PR state, body, threads, and patch from the files the dispatcher staged (`.review/`, `refs/pr/*`); with none staged, return the fetch to the dispatcher in the first reply instead of a verdict (seen: a dispatched review returned only "blocked by the environment" after `gh pr view` failed to connect). Keep `headRefOid` and `baseRefOid`: the report ends with them, so a later pass can scope itself to whatever lands after this one.

   **Incremental re-verification** (`--since <sha>`): a PR under review is re-read every time its author pushes, and re-analyzing the whole patch each round costs enough that the re-read quietly gets skipped, which is the failure this exists to prevent. Given `--since <sha>`, fetch only the delta by immutable SHAs in the PR's base repository, using the `headRefOid` from the `gh pr view` above: `gh api -H 'Accept: application/vnd.github.diff' repos/<owner>/<repo>/compare/<sha>...<headRefOid>` for the patch and `gh api repos/<owner>/<repo>/compare/<sha>...<headRefOid> --jq '.status, (.commits[] | .sha[0:7] + " " + (.commit.message | split("\n")[0]))'` for what landed. The step 4 dimensions judge that delta instead of the full patch, while the full-PR state from `gh pr view` still loads as context. Necessity stays judged against the whole PR and is never re-derived from the delta, since a clean delta can still belong to a PR that should not exist. Confirm `<sha>` is an ancestor of the head (the compare `status` is `ahead` or `identical`; `diverged`, `behind`, or a failed lookup means it is not); if it is not, a force-push rewrote the range, so say so and run `gh pr diff <num>` for the full patch rather than reporting on a diff that does not mean what it claims.

2. **Fetch the linked issue** (if any) via `gh issue view <issue-num>`. Judge correctness against what the issue actually requested, not just what the PR claims; the gap is itself a finding. Overpromising, a `Closes #X` that only partially delivers, is itself a necessity finding; see Rules.

3. **Search for duplication and prior art** (early, in parallel with reading the diff) to find out whether the PR is needed at all:
   - `gh pr list --search "<keywords>" --state all` and `gh issue list --search "<keywords>" --state all` for competing open PRs, an already-merged fix that supersedes this one, or a duplicate issue. A closed PR is as informative as an open one: read its closing comment, since why an approach was abandoned is often why this PR should not take the same path.
   - Grep the codebase for the feature or function the PR adds: does equivalent functionality already exist that the PR should reuse rather than re-implement?
   - Note any external or ecosystem artifact the PR may be reinventing (published package, sibling repo, existing CLI command, hosted service). Verify a load-bearing claim about a third-party API by reading its source at the pinned version (`read-source` when installed) rather than trusting docs or memory.

4. **Pick verification dimensions**, evaluated in this order:
   - **Necessity and justification** (gating), should this PR exist? Check: (a) the problem is real and not already solved in the codebase; (b) it does not duplicate an existing, in-flight, or already-merged PR; (c) it does not re-implement functionality that already exists in the repo or an ecosystem artifact it should reuse (per step 3); (d) the linked issue's actual ask is met and not overpromised; (e) the value justifies the added code and its long-term maintenance surface.
   - **Correctness**, does the diff fix what the issue or description describes? Restate the claim falsifiably first (the condition, the observable, and what counts as fixed), then measure against that. Say whether the diff removes the cause or patches a symptom one layer down; a symptom patch that leaves the cause reachable is Push back (seen: four covering PRs passed this way were overturned when the user asked whether they really fixed the root). When the fix targets runtime behavior (a crash, thrown error, wrong output, environment difference), prove it in a worktree (`gh pr checkout` and `git apply` never run in the primary checkout; seen: a review changed files on the user's checked-out branch and they had to ask for it to be undone): `git worktree add --detach .claude/worktrees/verify-<num> && cd .claude/worktrees/verify-<num> && gh pr checkout <num> --detach` (detached, because the PR branch may already be checked out in the primary worktree), confirm `git rev-parse HEAD` equals `headRefOid`, install the workspace's dependencies before the first run with the package manager version the repo pins (`packageManager`, through `mise exec` when that is how the machine provides it) and build the workspace packages the tested code imports (`pnpm turbo build --filter=<pkg>^...` or the repo's equivalent), because a fresh worktree has neither (seen: a test run that failed on a missing `node_modules/.bin/vitest`, and tests that failed on another package's unbuilt `dist`), run every piped test command under `set -o pipefail` (seen: a merged-tree run reported exit 0 that was `tail`'s while pnpm never started), and when the PR forked from an older base than `origin/<base>`, also judge a throwaway merge of the head into the fetched base, because a green branch can fail once merged (seen: focus tests that passed on the PR and failed after merging main). Run the repro or the PR's added tests against the real code to confirm the bug is gone, then remove the worktree. When the sandbox refuses the worktree, the install, or the test runner, run the real source of the head and of the merge base in an in-memory harness and label that evidence as such in the report. Prove both sides: the symptom appears on the merge base and disappears on the head under the same command and inputs; a symptom that never shows on the base means the PR fixes nothing observable, which is its own finding. For a UI-facing PR, take render evidence in a browser (`verify-ui` when installed); for a CLI or TUI-facing PR, run the command in the worktree and capture its output; a diff that reads right can still render wrong. A diff that looks correct but does not resolve the bug is the failure this catches.
   - **Test quality**, are new tests adequate and matched to the repo's existing patterns (mock style, helper conventions, naming)? Run the new tests against the base source with only the source reverted: a test that passes there proves nothing about the change (seen: new tests that passed unchanged on the base source).

   Two Correctness checks for specific PR shapes: a PR that claims a sweep (every caller, every site) is grepped repo wide for the pattern, and a site it missed is Blocking (seen: a sweep found incomplete only by grepping siblings); a PR that claims behavior is unchanged is checked by running the old and new implementations side by side on the same generated inputs rather than by reading.
   - **Conventions and paradigm conformance**, does the change match how this codebase already does things? Read `AGENTS.md` and `CLAUDE.md` first; a written repo rule outranks a sibling precedent (seen: users re-asked about the repo's written rules and the maintainers' direction about 32 times after reports that only compared siblings). Judge each changed surface against its nearest in-repo precedent (the sibling hook, test, doc example, or type), not against generic best practice or your taste: changeset format, naming, export placement, file structure, lint rules, and the area's architectural patterns (state access, memoization, guards, module boundaries). Reusing an existing internal API beats adding a new one. On a contributor PR, the maintainers' recent review comments (on this PR and on recently merged PRs in the same area) set direction. A choice that mirrors an existing sibling conforms even when you would write it differently; a difference is a deviation only when you can cite the established pattern or written rule it breaks.
   - **Side effects**, does the change interact safely with adjacent code paths (other plugins, IME composition, related event handlers, neighbouring modules)?

   Skip dimensions that don't apply (no tests added: surface that as its own finding instead of running the dimension). Never skip Necessity.

5. **Dispatch parallel investigation** for any dimension requiring 3+ files. Use `Explore` agents in parallel:
   - Necessity: search open and merged PRs and issues for overlap, and the codebase and ecosystem for functionality the PR duplicates or should reuse.
   - Test quality vs repo patterns: compare the new test file to other tests in the same area; identify mismatches and coverage gaps.
   - Conventions and paradigm conformance: map each changed surface to its nearest in-repo precedent (sibling hook, test, doc example, type) and compare against THAT after the written rules in `AGENTS.md` and `CLAUDE.md`, which outrank it, citing paired `file:line` for the change and the pattern or rule it breaks. Add a completeness-critic pass that re-checks each flagged deviation against the shipped code, since diff-summary pattern-matching both misses idioms and invents deviations.

   For correctness and side effects, use direct `Read`/`Grep`.

6. **Treat CI and review state as data, not verdict**. Green CI proves nothing about correctness, only that no automated check failed; always read the diff. A bot's "no issues found" is one data point, not absolution, and CI says nothing about necessity. Pending checks and unposted reviews are operational blockers until they settle. Never wait for checks inside this skill: report a pending check as pending in the CI row and in Merge readiness, since `ship-pr` owns the wait (seen: reviews blocked in a CI watch while the user had already merged the PR). A completed bot review is data for `/verify-pr-comments`, not a skip. A human's `CHANGES_REQUESTED` and an unresolved review thread remain blockers even when every quality dimension is OK. Surface these; a clean quality read does not mean the PR is mergeable right now.

7. **Classify each finding**:
   - **Blocking**, must fix before merge; for necessity, a reason not to merge at all (redundant with existing code, duplicates another PR, premise does not hold, overpromised closure).
   - **Polish**, would improve the PR but a maintainer would not push back (style preference, wording cleanup).
   - **Pre-existing**, gap that predates the PR. Surface it but do NOT block. Mark it **fold in** when the fix stays inside files the PR already touches, is small enough to review with the PR, needs no product or API decision, and is covered by the PR's own tests or checks; suggest a follow-up issue only for a gap that fails that test.

8. **Report** in this structure:

   - **PR summary**, number, title, head SHA, mergeable state, link to the linked issue if any. Name the scope judged: the whole patch, or `<sha>..<head>` when `--since` narrowed it.
   - **Per-dimension verdict table**:

     | Dimension | Verdict | One-line note |
     |-----------|---------|---------------|
     | Necessity | OK / minor / fail / inconclusive | fail = redundant or unjustified; inconclusive = the duplicate search did not finish or never ran (GitHub unreachable, or a run offline by design), never OK (seen: a Necessity OK while the report said the duplicate scan had not completed) |
     | Correctness | OK / minor / fail / inconclusive | inconclusive = the measurement itself failed (no valid baseline, repro would not run); never soften it to OK |
     | Test quality | OK / minor / fail | |
     | Conventions / paradigm | OK / minor / fail | deviation must cite the in-repo pattern it breaks |
     | Side effects | OK / minor / fail | |
     | CI | green / failing / pending / stale / inconclusive | stale = base commits since the run touch files the PR changes; inconclusive = GitHub unreachable; read from `statusCheckRollup` on the Verified head, never from a local run, which is Correctness evidence (seen: a CI row of "green" filled from a local test run while the checks were still pending); pending = checks still running; report it, never wait |

   - **Findings**, one subsection per non-OK dimension, with `file:line` (or PR, issue, repo) evidence and a concrete suggested fix, pushback, or redirect. Label each Blocking, Polish, or Pre-existing.
   - **Final recommendation**, exactly one of:
     - **Close or redirect**, the PR is redundant or unjustified: its goal is already met, or better met, by existing code, a published package, a sibling repo, or another PR. Name what covers it, and call out the one genuinely novel slice (if any) worth salvaging as a smaller follow-up.
     - **Merge as-is**, necessity holds and every other dimension is OK with no Blocking items.
     - **Merge after small fixes**, necessity holds; list each Blocking item with `file:line` and the concrete change, and say whether every fix passes the step 7 fold-in test, which lets a maintainer landing the PR push them instead of waiting on the author.
     - **Push back**, necessity holds but the implementation needs significant rework; explain why.

     When another open PR covers the same ground, judge both on the step 4 dimensions and name which one lands and what to take from the other, with no hedged second recommendation (seen: "merge after fixes, though closing costs nothing" handed the decision back to the user).
   - **Merge readiness**, separate from the quality verdict: note any operational blocker that still gates the actual merge even when the recommendation is Merge as-is, namely a pending check or unposted review, a human's `CHANGES_REQUESTED`, or unresolved review threads (step 6). Point to `/verify-pr-comments` for working through the threads.
   - **Optional follow-ups**, bulleted Polish items the author can take or leave and Pre-existing gaps, each gap marked fold in (with `file:line` and the concrete change) or follow-up issue (with the part of the fold-in test it fails). Propose opening an issue only for the latter. Leave the section out when it has no item, as any section with nothing in it.
   - **Verified head**, the `headRefOid` this pass judged and the `baseRefOid` it was judged against, the head given as the `--since` value the next pass should use. The recommendation above is good for that pair and no other.

### Rules

- A recommendation binds to the head SHA it was computed on. Commits pushed after it are unverified however small they look, and green CI on them substitutes for nothing, since CI proves the tree builds and says nothing about the dimensions in step 4; re-run with `--since <that sha>`.
- Every `file:line` in the report comes from a command that printed it in this run (`grep -n`, `nl -ba`, a diff hunk header counted forward), never from memory, and the text to post carries no local paths, sandbox notes, or narration of the run; put those in a note to the user above it (seen: blind review runs cited `redirect.js:9` for a change on line 6 and pasted sandbox paths into the review text).
- An inaccurate `Closes #X` (scope, files, or behavior the diff does not ship) is a finding even when the shipped code works.
- This skill is read-only analysis; do not modify files (fixes happen in a follow-up step or a separate skill invocation). The one exception is step 4's throwaway repro worktree: check out the PR, run it against the real code, then remove the worktree. Never commit, never push to the PR.
- Use the same language as the user's input when reporting.
