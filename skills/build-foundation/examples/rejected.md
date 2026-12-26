# Rejected report

---

I set up a solid infrastructure layer for the app. I added a new `infra/` folder with a TypeScript task runner that wraps all the build and test commands, a Docker-based CI image, and an `INFRASTRUCTURE.md` describing best practices: always run tests before committing, avoid unnecessary disk writes, and keep memory usage low. Diagnostics pass because both apps call `exportLogs()` and the preview hides secrets. The app should now be much more efficient and agents will follow these guidelines.

---

What is wrong:

- `a new infra/ folder with a TypeScript task runner`: a second system beside the repository's own `make verify` and its cache.
- `a Docker-based CI image`: no measured gap asked for it.
- `INFRASTRUCTURE.md describing best practices`: sentences an agent has to remember, with no budget, no measurement, and no mechanism behind them.
- `much more efficient`: no pillar table, no before and after, and no planted failure.
- No verdict separates what was run from what was read, so a reader takes an unproven claim for a passed check.
- `Diagnostics pass`: a call site cannot show that the saved file contains the current fault, and a masked preview leaves the stored records and the actual export unchecked.
