# Rejected report

> Build takes ten minutes. Split it four ways, enable caching and ignore docs pushes. Local tests passed in two minutes, so every PR will save eight minutes and the bill will fall by 80%.

- No matched heads, sample size, measured steps or last required result support the wait claim.
- Four workers repeat setup. No measured distribution or runner totals support the cost claim.
- Cache upload and restore can exceed the work avoided.
- No replay establishes that docs are irrelevant or that a required result still reports.
- A passing local test exercises neither the remote timing nor the failure and fallback paths.
- Treating a long queue as proof of scarce machines misses scheduled holds. Calling a cancelled job free without checking VM teardown misses idle charges.
- Grouping every release by a unique run label hides trends. Removing architecture, toolchain or trust labels combines incompatible work.
