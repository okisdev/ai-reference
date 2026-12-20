# AI Reference

A collection of skills for AI coding assistants. Packaged instructions that extend agent capabilities.

Follows the [Agent Skills](https://skills.sh) format.

## Available

### Flows

Most work follows one of these paths.

- **Planned work:** `execute-plan` tracks an approved set of changes through verification, including a handoff or restart.
- **Change to merge:** `verify-issue` or `diagnose-root`, the change, then `ship-pr` (which composes `integrate-branch`, `commit-changes`, `create-pr`, `verify-pr`, `verify-pr-comments`, `approve-pr`).
- **Backlog:** `triage-backlog`, then per item `adopt-pr`, `approve-pr`, and `ship-pr`; `draft-reply` writes what gets posted.
- **Shipping:** `release-changes`, with `upload-testflight` for Apple builds.
- **Product journeys** use `design-experience` for app, SDK and CLI flows, `build-web-app` for web features, `localize-app` for languages and `audit-performance` to measure waits.
- **UI:** `design-system` once, then `build-ui` (or `design-dashboard`), `plan-charts`, `find-icon`, `verify-ui`, `review-ui`, and `sweep-ui`; `mirror-reference` for an outside reference.
- **Evidence:** `audit-usage` discovers friction, `inspect-db` and `read-source` check specific claims, and `recap-activity` reconstructs a timeline. Use `compare-products` to evaluate alternatives.
- **Foundation:** `build-foundation` once per app and again when it drifts, with `speed-up-workflow` for development time, `optimize-ci` for CI waits and runner use, and `prune-tests` for expensive tests.
- **Upkeep:** `refactor-repo`, `retire-legacy`, `prune-tests`, `speed-up-workflow`, `upgrade-deps`, `normalize-md`, `clean-memory`, `organize-commits`, and `distill-session` to tune the skills from their use.

### Skills

#### execute-plan

Track every approved item through handoffs and verification. A status check stays read-only.

**Triggers:** "Implement everything we agreed on except the import", "What is still missing from our plan?" ([example](skills/execute-plan/examples/delivery.md))

#### integrate-branch

Create a branch, move work or resolve conflicts while preserving staged and unstaged changes.

**Triggers:** "Move these changes to a new branch", "Bring the worktree back into main and resolve conflicts" ([example](skills/integrate-branch/examples/integration.md))

#### commit-changes

Group the requested changes by purpose, preserve excluded staging and verify contents and signatures.

**Triggers:** "Commit my changes", "Split these changes into commits" ([example](skills/commit-changes/examples/grouped.md))

#### organize-commits

Regroup work across existing commits with a recovery point and explicit permission to rewrite history.

**Requires:** `commit-changes`

**Triggers:** "Clean up the commits on this branch", "Reorganize this branch's history" ([example](skills/organize-commits/examples/regroup.md))

#### create-pr

Open a PR in the repository's style after checking the branch, diff and title.

**Triggers:** "Open a PR", "Create a pull request for this branch" ([example](skills/create-pr/examples/fix.md))

#### verify-issue

Reproduce the issue, test proposed fixes against the original symptom and report the evidence.

**Triggers:** "Verify issue #123", "Is this issue still valid?" ([example](skills/verify-issue/examples/already-fixed.md))

#### verify-pr

Judge necessity, behavior, tests, local conventions and CI on the exact PR revision.

**Triggers:** "Should we merge PR #456?", "Verify this PR before merge" ([example](skills/verify-pr/examples/merge.md))

#### verify-pr-comments

Check each human and automated review comment for staleness and validity on the current head.

**Triggers:** "Check the PR review comments", "Verify the bot comments on #456" ([example](skills/verify-pr-comments/examples/triage.md))

#### approve-pr

Post a maintainer approval only for a verified, eligible revision.

**Requires:** `verify-pr`, `verify-pr-comments`, `draft-reply`

**Triggers:** "Approve PR #4621", "Review and approve this PR" ([example](skills/approve-pr/examples/approval.md))

#### ship-pr

Take a change through PR creation, checks, review, gated merge and cleanup.

**Requires:** `integrate-branch`, `commit-changes`, `create-pr`, `verify-pr`, `verify-pr-comments`, `approve-pr`, `draft-reply`

**Triggers:** "Ship this change", "Take this PR to merge" ([example](skills/ship-pr/examples/run.md))

#### adopt-pr

Take over a contributor's PR, preserve authorship and show the proposed changes before pushing.

**Triggers:** "Take over this contributor's PR and fix it", "Optimize this PR but don't commit yet" ([example](skills/adopt-pr/examples/adopt.md))

#### triage-backlog

Classify open issues and PRs, then work through approved batches and track each outcome.

**Triggers:** "Go through all open issues and PRs and batch them", "What's the next batch?" ([example](skills/triage-backlog/examples/plan.md))

#### draft-reply

Check the facts and draft a reply in the user's voice. Send only an approved draft.

It also writes the maintainer's review summary to a PR's author after a takeover, saying only what the diff cannot, and returns it to `approve-pr` or `ship-pr` to post with the review.

**Triggers:** "Draft a closing reply, don't send it yet", "Send and close" ([example](skills/draft-reply/examples/github.md))

#### release-changes

Deploy or cut a release in dependency order. Verify every named change at each destination and record recovery points.

**Triggers:** "Push the schema and deploy the API", "Deploy the platforms that changed" ([example](skills/release-changes/examples/release.md))

#### upload-testflight

Archive and upload an Apple build, then confirm delivery in App Store Connect.

**Triggers:** "Send a TestFlight build, bump only the build", "Upload the next build and submit it for testing" ([example](skills/upload-testflight/examples/upload.md))

#### upgrade-deps

Update dependencies and workflow pins, respect SDK constraints and explain every hold.

**Triggers:** "Upgrade all dependencies", "Bump deps and fix what breaks" ([example](skills/upgrade-deps/examples/run.md))

#### find-icon

Verify a brand or interface icon against its source before using its artwork.

**Triggers:** "Find an icon for Zed", "Add icons for the remaining providers" ([example](skills/find-icon/examples/delivery.md))

#### verify-ui

Verify a browser journey with real data, measurements and intermediate frames. Report untested states.

**Triggers:** "Verify the UI change in the browser", "The spacing still looks wrong, check it" ([example](skills/verify-ui/examples/render-check.md))

#### refactor-repo

Compare the cost of a realistic extension before and after refactoring, then verify existing behavior.

**Triggers:** "Decouple our providers", "How hard is it to add the next integration?" ([example](skills/refactor-repo/examples/pass.md))

#### retire-legacy

Check live consumers, stored data, mixed versions and recovery before removing old paths.

**Triggers:** "Who still uses the old protocol?", "Remove obsolete compatibility paths safely" ([example](skills/retire-legacy/examples/retirement.md))

#### prune-tests

Measure test costs and retain coverage of behavior at the cheapest reliable layer.

**Triggers:** "The tests take forever, see which ones we don't need", "Our e2e suite is bloated and flaky" ([example](skills/prune-tests/examples/pass.md))

#### speed-up-workflow

Measure workflow bottlenecks, fix the largest recurring cost and compare timings.

**Triggers:** "Everything the agent does takes forever, find out where the time goes", "It reruns every test after each change" ([example](skills/speed-up-workflow/examples/report.md))

#### optimize-ci

Find which checks hold up a change, cut wasted runner time and verify that every required behavior stays covered.

**Triggers:** "Why does CI take ten minutes on every PR?", "Can we cut our Actions bill without delaying feedback?" ([example](skills/optimize-ci/examples/report.md))

#### build-foundation

Set up scoped checks, reliable releases and runtime budgets. Verify safe diagnostics from fault to export.

**Triggers:** "Set up the base layer for this new app", "Our apps keep hitting the same infrastructure problems, clean this one up" ([example](skills/build-foundation/examples/report.md))

#### read-source

Answer dependency and CLI questions from the pinned source, then test the relevant behavior.

**Triggers:** "Does this API exist in our version?", "Check the source of this package" ([example](skills/read-source/examples/answer.md))

#### inspect-db

Inspect live data and schema drift with targeted SQL. Writes require explicit scope.

**Triggers:** "What's actually in the users table?", "Check the live schema against our drizzle schema" ([example](skills/inspect-db/examples/inspection.md))

#### audit-performance

Measure the time from an action to a usable result, isolate repeated work and check that a faster path stays correct as data grows.

**Triggers:** "Why do larger accounts wait so long to open the app?", "Make scrolling smooth again" ([audit](skills/audit-performance/examples/audit.md), [fix](skills/audit-performance/examples/fix.md))

#### audit-usage

Rank friction in real user journeys using measured outcomes, cohorts and coverage gaps.

**Triggers:** "What problems have people run into lately?", "Look at production usage and find improvements" ([example](skills/audit-usage/examples/audit.md))

#### design-system

Record shared design rules, product overrides, exemplars and checks.

**Triggers:** "Turn our projects' design rules into one shared design system", "Write down how we design so you stop drifting" ([example](skills/design-system/examples/system.md))

#### design-experience

Design the path to a first result and back to unfinished work, including interruptions, access changes and developer setup.

**Triggers:** "Rethink onboarding and what returning users see", "Make our CLI easier to set up and upgrade" ([product](skills/design-experience/examples/product.md), [developer](skills/design-experience/examples/developer.md))

#### build-web-app

Build a web app or feature from the first user action through business rules, data and a fresh read. Check the cost of repeated work, navigation across visits and the first real integration.

**Triggers:** "Build a web app for collecting meter readings" ([new app](skills/build-web-app/examples/new-app.md)), "Let supervisors reopen a submitted inspection" ([existing feature](skills/build-web-app/examples/existing-feature.md))

#### localize-app

Add or review multilingual support across screens, APIs and notifications.

**Triggers:** "Add multilingual support to this app", "Audit our i18n before adding another language" ([catalog](skills/localize-app/examples/typed-catalog.md), [review](skills/localize-app/examples/migration.md))

#### build-ui

Build from the design system and verify the assembled journey across states.

**Triggers:** "Redo the settings page in our design", "Build a filter dropdown like our others" ([example](skills/build-ui/examples/build.md))

#### review-ui

Review design changes against explicit rules and give ranked findings with precise fixes.

**Triggers:** "What's wrong with this page's design?", "Review the UI in this diff" ([example](skills/review-ui/examples/review.md))

#### sweep-ui

Find, fix and remeasure UI defects across visible and hidden surfaces.

**Requires:** `verify-ui`

**Triggers:** "Find every screen we haven't redesigned", "Go through every page and fix the details yourself" ([example](skills/sweep-ui/examples/sweep.md))

#### personal-web-design

Apply the maintainer's web style to browser and desktop web apps.

**Requires:** `design-system`

**Triggers:** "Build this page in my style" ([example](skills/personal-web-design/examples/applied.md))

#### personal-macos-design

Design native Mac surfaces in the maintainer's style.

**Requires:** `design-system`

**Triggers:** "Add a menu bar item in my style" ([example](skills/personal-macos-design/examples/applied.md))

#### personal-ios-design

Design iPhone and iPad surfaces in the product's style with native interactions.

**Requires:** `design-system`

**Triggers:** "Design this iPhone screen my way" ([example](skills/personal-ios-design/examples/applied.md))

#### design-dashboard

Design a dashboard around measured usage, real data and the product's design system.

**Requires:** `plan-charts`, `mirror-reference`, `verify-ui`, `design-system`

**Triggers:** "Completely redesign the dashboard", "Every element is a big block, we need to show more" ([example](skills/design-dashboard/examples/blueprint-excerpt.md))

#### plan-charts

Choose metrics and chart forms from the questions users ask and the data available.

**Triggers:** "What else could we show on the dashboard?", "We removed too many charts, which ones come back and in what form?" ([example](skills/plan-charts/examples/catalog-excerpt.md))

#### diagnose-root

Reproduce a failure and trace it to the cause. An analysis request stops at diagnosis.

**Triggers:** "Why does this keep happening?", "Is this a root fix?" ([example](skills/diagnose-root/examples/diagnosis.md))

#### recap-activity

Reconstruct activity from deduplicated records over a specified time window.

**Triggers:** "What did I ship in the org this week?", "Which Vercel deployments failed this month?" ([example](skills/recap-activity/examples/digest.md))

#### compare-products

Compare products on matching user tasks and separate measured gaps from feedback and unknowns.

**Triggers:** "Where do competitors beat us?", "Benchmark the same workflow across these apps" ([example](skills/compare-products/examples/comparison.md))

#### mirror-reference

Adapt patterns from an outside reference using the product's own components and conventions.

**Triggers:** "Build something like this reference", "Look at kumo-ui and adapt the pattern" ([example](skills/mirror-reference/examples/deviation.md))

#### distill-session

Find missed requests, recurring corrections and workflow gaps in session histories. Propose evidence-backed changes.

**Triggers:** "How are our skills being used?", "Turn yesterday's debugging into a skill edit" ([example](skills/distill-session/examples/proposal.md))

#### normalize-md

Check Markdown against its readers, the code and the cost of its rules.

**Triggers:** "Clean up AGENTS.md", "Go through every md in the repo and question it" ([example](skills/normalize-md/examples/challenge.md))

#### clean-memory

Verify shared or standalone project memory against current evidence and retain only durable facts.

**Triggers:** "Remember this about the repo", "Clean up the project memory" ([example](skills/clean-memory/examples/pass.md))

## Installation

### Claude Code

```bash
npx skills add okisdev/ai-reference
```

Each skill also installs on its own, and one marked **Requires** installs with what it needs:

```bash
npx skills add okisdev/ai-reference --skill clean-memory
npx skills add okisdev/ai-reference --skill organize-commits commit-changes
```

Update with `npx skills update -g -y`. Change a skill in this repository and reinstall it; an installed copy edited in place is overwritten by the next update.

### OpenAI Codex and Grok

Codex scans `~/.agents/skills` (user) and `.agents/skills` (repo), not `~/.claude`, and it follows symlinks. Clone the repo and link the skills you want into a scanned path:

```bash
git clone https://github.com/okisdev/ai-reference.git
mkdir -p ~/.agents/skills
for d in ai-reference/skills/*/; do ln -s "$(cd "$d" && pwd)" ~/.agents/skills/"$(basename "$d")"; done
```

Grok scans `~/.grok/skills`, which should link to the same `~/.agents/skills` store. Codex loads `ship-pr` only when invoked (`$ship-pr`). Codex and Grok agents run each skill's `## Context` probes themselves.

## Usage

Skills are available once installed, and the agent uses them when a task matches. For example:

```
Optimize the codebase
```
```
Move these uncommitted changes to a new feat branch
```
```
Verify the review comments on PR #123
```

## Contributing

Changes to a skill follow [AUTHORING.md](AUTHORING.md); the checks a change runs are in [AGENTS.md](AGENTS.md).

## License

MIT
