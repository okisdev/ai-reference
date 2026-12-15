---
name: verify-issue
description: Fetch a GitHub issue and verify its claims against the codebase with concrete evidence.
argument-hint: "<issue-number-or-url>"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
Default branch: !`out=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); echo "${out:-main}"`

## Instructions

**The one rule: run the claim the conclusion hangs on.** A runtime claim that was only read is a suspicion, and a PR covers an issue only once the issue's own repro has run on its head and stopped failing. The bar is a report a maintainer could act on without repeating a check, every row pinned to `file:line`, a repro and its output, or an upstream source ref: open the closer of [examples/already-fixed.md](examples/already-fixed.md) and [examples/covering-pr.md](examples/covering-pr.md) before writing, and check the draft against [examples/rejected.md](examples/rejected.md).

Verify a GitHub issue against the current codebase. Execute immediately without asking.

Match verification depth to what the conclusion rests on; escalate past reading when it hinges on runtime behavior, an environment difference, a third-party API's real shape, or a flaw in the issue's own reasoning.

### Process

1. **Fetch issue**: Run `gh issue view $ISSUE_NUMBER --json title,body,labels,state,author,comments` (`$ARGUMENTS` is an issue number like `3766` or a full GitHub issue URL). Extract the title, body, every technical claim, and the issue's own proposed conclusion or fix. Download and read image attachments from the body when they carry the evidence (a screenshot often is the claim); when the evidence lives in a video or an attachment that cannot be read, say so instead of silently judging without it.

2. **Decompose into claims, and find the load-bearing one**: Sort each claim into the bucket that determines how it's verified:
   - **Codebase claim**, about how a specific file, function, type, or behavior works. Verify by reading the code.
   - **Scope claim**, about what is or isn't handled anywhere in the project. Verify by full-repo search, not just the named file.
   - **External claim**, about web standards, ARIA specs, third-party library behavior, runtime APIs, or browser conventions. Verify against authoritative sources and judge how load-bearing the claim is.

   Then identify the **load-bearing claim**, the one the conclusion actually hinges on, and restate it falsifiably (the condition, the observable, and what would disprove it) before verifying. The issue's own framing and reasoning (its "because X, option Y is safe") are claims to test, not premises to accept; verify that one deepest.

3. **Search for prior art** (parallel with step 5): Run `gh pr list --search "<keywords>" --state all` and `gh issue list --search "<keywords>" --state all` to surface duplicate issues, in-flight PRs, or already-merged fixes. Pull the diff and CI status of any exact match. Read the closing comment of any closed PR or closed duplicate issue: the reason a fix was abandoned, or a duplicate closed as wontfix, by-design, or not-planned, is often the real answer.

4. **Choose verification depth per claim**: escalate up this ladder per the intro's triggers, not the whole ladder per claim.
   - **L0 Read**: read the actual source. The default for codebase claims.
   - **L1 Search**: full-repo grep for scope claims; confirm the behavior isn't compensated for elsewhere (if the issue says "key X is unhandled in file Y", grep the whole repo for X). Note whether any test covers the path.
   - **L2 Reproduce**: for any claim about runtime behavior (a crash, a thrown error, wrong output, an environment-specific difference), run it, don't infer it. Write a minimal repro with the repo's own test runner, import the **real** code under test, and observe the actual result. The discriminating symptom counts as reproduced only when it appears twice from a reset starting state; state inspection may confirm what was observed, never inject or force the symptom. Use the same repro to test the issue's **proposed fix's** premise, not just the bug. If a behavioral claim does not reproduce on current code, check `git log` / `git blame` for a fixing commit before concluding; 'already fixed in `<sha>`' is proven by showing the symptom on that commit's parent with the same repro, not by the commit message alone, and it is a distinct outcome from 'never valid'; the two warrant different responses to the issue.
   - **L3 Upstream**: for external, library, or runtime-API claims, read the source (`read-source` when installed), picking the rung by question type (installed code, the published npm artifact, or the upstream repository pinned to the release tag) and owns the tag and URL resolution mechanics. Check the version range the claim concerns, not just `main`, and don't trust the issue's characterization of a third-party API, or your own memory of it.
   - **L4 Adversarial**: for the load-bearing claim and the issue's conclusion, try to **refute** it, not confirm it. Spell out what would have to be true for the conclusion to be wrong, then check each. When refutation spans many files or sources, dispatch independent agents in parallel (an `Explore` agent for upstream source, a separate refuter prompted to break the conclusion) so the check isn't anchored on your first read.

5. **Verify each claim** at the chosen depth, gathering concrete evidence (file paths, line numbers, exact snippets, observed repro output, upstream source refs). Run independent checks in parallel: keep light verification (L0/L1) as direct `Read`/`Grep`/`Glob` to keep context tight; fan heavier work (L2 repro, L3 upstream, L4 refutation) out to agents when it spans many files or sources.

6. **Report** in this structure, in the same language as the user's input, noting version differences when a claim references a specific version:

   - **Issue summary**, one line on what the issue requests.
   - **Verification table**, one row per claim. Note the method when it went beyond reading:

     | # | Claim | Result | Evidence |
     |---|-------|--------|----------|
     | 1 | description | Confirmed / Refuted / Partial / Inconclusive / Already fixed in `<sha>` | `file:line`, or "confirmed by repro", or "checked against <lib> source v0.79 to v0.86". Brief explanation. Inconclusive = the check itself failed (repro would not run, environment blocked it); state what blocked it rather than rounding to Confirmed or Refuted. |

   - **Prior art**, related open, merged, or closed PRs and issues from step 3, with number, state, and a one-line summary (for a closed PR, why it was closed; for a closed duplicate issue, the close reason, such as wontfix, by-design, or not-planned).
   - **Conclusion**, whether the issue is valid. State which claim is load-bearing and how deeply it was verified. Call out any inaccurate framing in the issue body, especially load-bearing reasoning the issue relied on that proved wrong, even when the practical request still stands. If a duplicate was closed as wontfix, by-design, or not-planned, treat that as the maintainer already having ruled on this exact request and factor it into the validity call. A long-closed issue with the same symptom that was closed as fixed is the opposite signal: a regression lead, not a duplicate to close against.
   - **Extra findings**, adjacent gaps surfaced during verification that aren't in the issue itself.
   - **Possible fix directions**, brief suggestions if the issue is valid and no covering PR exists. A PR counts as covering only after the issue's own repro or entry point has run against that PR's head (in a throwaway worktree, never the primary checkout), and the report says whether it removes the cause or masks the symptom; a `Fixes #X` line or green CI is not that evidence (seen: four covering PRs were accepted without running the issue's repro on their head). If a covering PR (open or closed) is confirmed that way, recommend running `/verify-pr` on it instead of proposing a new fix, and note why a closed one was abandoned. A PR whose head still shows the symptom does not cover the issue; keep it under Prior art, contrast its tested path with the failing path and propose the fix at their source. Reserve any review referral for a head that has passed the original repro.
