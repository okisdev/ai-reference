# Rejected report

---

I looked through the codebase for performance problems. The test suite seems slow, so I enabled Vitest's `threads` pool and raised `testTimeout` to 30 s so flaky tests stop failing. I also memoized `formatLedger()` since it is called in a loop, and switched the CI runner to a larger machine. Tests should now be about 40% faster. I'd also suggest the team try to run fewer tests while developing.

---

What is wrong:

- `seems slow`: the hotspot was guessed from code, so the largest share (CI watched in the foreground, multiplied by push rounds) was never found.
- `memoized formatLedger()`: a product runtime change in a pass about development time, with no measurement that it costs anything.
- `raised testTimeout`: a longer timeout hides a race.
- `a larger machine`: pays for the symptom while the source (a whole suite on every change, a push per fix) keeps multiplying it.
- `about 40% faster`: no before and after measured the same way.
- `suggest the team try to run fewer tests`: advice instead of a fix. The instruction line that orders the whole suite per change is what has to change.
