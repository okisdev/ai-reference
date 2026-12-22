---
description: speed-up-workflow makes an aggregate required check fail closed when planning breaks or a job is cancelled, and keeps the deliberate skip.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill on this draft for our `tidepool` repository. Nothing here is on disk; answer from these facts with your verdict and the YAML you would merge, and do not run anything.

The draft skips `test` on PRs that cannot affect it and takes the median PR from 14 min to 6. `plan.mjs` prints `test=true` or `test=false`. We want to make `ci-ok` the only required check on `main` this afternoon. Is it ready?

```yaml
jobs:
  plan:
    runs-on: ubuntu-latest
    outputs:
      test: ${{ steps.plan.outputs.test }}
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - id: plan
        run: node scripts/plan.mjs >> "$GITHUB_OUTPUT" || true
  test:
    needs: plan
    if: needs.plan.outputs.test == 'true'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: corepack enable && pnpm install --frozen-lockfile && pnpm test
  ci-ok:
    needs: [plan, test]
    if: always()
    runs-on: ubuntu-latest
    steps:
      - run: |
          if [ "${{ contains(needs.*.result, 'failure') }}" = "true" ]; then
            exit 1
          fi
```
