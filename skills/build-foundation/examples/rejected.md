# Rejected report

---

I set up a solid infrastructure layer for the app. I added a new `infra/` folder with a TypeScript task runner that wraps all the build and test commands, a Docker-based CI image, and an `INFRASTRUCTURE.md` describing best practices: always run tests before committing, avoid unnecessary disk writes, and keep memory usage low. Diagnostics pass because both apps call `exportLogs()` and the preview hides secrets. The app should now be much more efficient and agents will follow these guidelines.

---

What is wrong:

- `a new infra/ folder with a TypeScript task runner`: a second system beside the repository's own `make verify` and its cache; the fix extends the mechanism that exists.
- `a Docker-based CI image`: a mechanism no measured gap asked for.
- `INFRASTRUCTURE.md describing best practices`: sentences an agent has to remember, not mechanisms; each pillar is held by a script, a lock, a cache, a check, or a measured budget, and the instruction file points at it in one line.
- `always run tests before committing`: restates the problem; the pillar is a scoped command per change and the full gate once before commit.
- `avoid unnecessary disk writes, keep memory usage low`: no budget, no measurement, no state; R1 names the number per state and the command that measures it.
- `much more efficient`: no pillar table, no before and after, and no planted failure proving any mechanism.
- `Diagnostics pass`: a call site cannot show that each saved file contains the current fault. A masked preview leaves the stored records and actual export unchecked.
