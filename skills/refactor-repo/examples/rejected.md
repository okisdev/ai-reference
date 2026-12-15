# Rejected report

This report claims savings without trying the next change and hides a failure.

> Deleted 400 lines. Adding a transport should be easy now. I added a plugin registry and a dependency, kept the old export as a precaution and wired the sample transport into the build. I skipped the failing retry test. `pnpm typecheck | tail -20` looked fine. Committed.

- A line count gives no evidence about the next transport. Compare the same trial across policy, adapters, consumers and tests, including work moved to registration.
- The registry has no demonstrated caller. The dependency bypasses existing helpers and violates the dependency rule.
- The export decision lacks release and usage evidence. No sweep or executable safety proof accounts for the deletions.
- The sample transport ships a throwaway experiment. Keep trials isolated and leave the tree uncommitted.
- Skipping a failing test hides a regression. The pipeline loses the typecheck status without `set -o pipefail` and the remaining verification rungs are missing.
- The report omits the scope, precedent, reuse decisions and documentation impact.
