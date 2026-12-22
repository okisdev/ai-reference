# Rejected report

A pass that reads fine and gets sent back. Compare yours against it before reporting.

````
Cleaned up the test suite. Removed about 300 tests that looked redundant or low value, and merged the e2e specs so each file launches the app once. Some e2e tests were flaky, so I added `retries: 2` and bumped the timeout to 90 s. The suite should be a lot faster now. Also added tests for the new export path while I was in there. All green.
````

Why each part fails:

- `Removed about 300 tests that looked redundant or low value`: no deletion names the test that still guards its behavior, so a behavior can lose its only guard unseen.
- `merged the e2e specs so each file launches the app once`: a shared launch trades isolation for about a second per test and leaves unit-provable logic at the most expensive layer.
- `added retries: 2 and bumped the timeout to 90 s`: both hide the race and add cost. The wait or leftover state behind the flake is fixed at its cause.
- `should be a lot faster now`: without a baseline and a rerun, the speedup is a guess.
- `Also added tests for the new export path`: this pass removes cost, and new coverage is a separate change.
- No planted fault: nothing shows that a moved or rewritten test fails when its behavior breaks, or that the shipped caller uses the decision the test covers.
- No write-time fix: nothing stops the same sleeps and end-to-end tests from being written again.
