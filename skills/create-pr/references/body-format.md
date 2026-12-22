# Body format (when no repo template was found)

```
closes #<n>

## summary

- <2 to 4 bullets, lead with user-visible change, then implementation>

## breaking changes

- <removed/renamed APIs, changed defaults, migration steps; OMIT this whole section if none>

## test plan

### already verified

- [x] <exact command + observable outcome, e.g. `pnpm --filter @x/y test` -> 42/42 green>

### reviewer should verify

- [ ] <concrete reproduction step naming the UI path / flag / API call and the expected observable outcome>

## notes

- <follow-ups, known limitations, attribution; OMIT this whole section if none>
```

Body rules:

- `closes #<n>` is the very first line, with no heading, and only when the merge resolves the whole issue. Give each issue its own line, and write one in another repository as `closes <owner>/<repo>#<n>`. A PR that delivers part of an issue opens with `part of #<n>` instead and says in `## notes` what remains.
- When the diff mixes hand-written files with generated or mechanical ones (lockfiles, snapshots, codemod output), name in the summary the files that carry the reviewable logic.
- When the change needs a rollout or migration order, state it in `## notes`.
- A docs-only, types-only, or changeset-only PR replaces the whole `## test plan` section with one line: `no test plan, <one-clause reason>` (e.g. `no test plan, docs only`).
