# Rejected report

---

I looked through the codebase for performance problems. The test suite seems slow, so I enabled Vitest's `threads` pool and raised `testTimeout` to 30 s so flaky tests stop failing. I also memoized `formatLedger()` since it is called in a loop, and switched the CI runner to a larger machine. Tests should now be about 40% faster. I'd also suggest the team try to run fewer tests while developing.

---

What is wrong:

- `seems slow`: no time budget; the hotspot was guessed from code instead of measured from sessions, CI runs, and local timings, so the largest share (CI watched in the foreground, multiplied by push rounds) was never found.
- `memoized formatLedger()`: a product runtime change in a pass about development time, with no measurement that it costs anything.
- `raised testTimeout`: a timeout raised to go faster hides a race and is forbidden; a slow or flaky test is a finding for `prune-tests` or the owner.
- `a larger machine`: pays for the symptom while the source (a whole suite on every change, a push per fix) keeps multiplying it.
- `about 40% faster`: a saving claimed with no before and after measured the same way.
- Fewer scheduled files alone cannot establish correctness. A fixture read as data must still invalidate its consumer even if the fixture also matches the test glob.
- `suggest the team try to run fewer tests`: advice instead of a fix at the source; the instruction line that orders the whole suite per change is rewritten into the scoped command plus the gate before commit, and the scoped command is run once to prove it works.
