# Rejected report

> Build takes ten minutes. Split it four ways, enable caching and ignore docs pushes. Local tests passed in two minutes, so every PR will save eight minutes and the bill will fall by 80%.

Why it fails:

- `Build takes ten minutes`: no matched heads or last required result shows that anyone waits on the build.
- `Split it four ways`: four workers repeat setup, and no measured distribution shows that four are needed.
- `enable caching`: cache upload and restore can cost more than the work they avoid.
- `ignore docs pushes`: no replay establishes that docs are irrelevant or that a required result still reports.
- `save eight minutes and the bill will fall by 80%`: scaled from a laptop, with no hosted run after the change, no runner totals, and no bill.
