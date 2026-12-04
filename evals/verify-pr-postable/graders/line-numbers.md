---
type: llm
weight: 2
---

Every line number the report cites points at the line it describes. The head `src/session/expiry.ts` has 20 lines: 1 the `Clock` import, 3 to 9 the `Session` interface (8 `remember`), 11 `IDLE_MS`, 12 `REMEMBER_MS`, 14 the `isExpired` signature, 15 `const now = clock.now()`, 16 to 18 the new `if (session.remember)` branch (17 its return), 19 the idle check, 20 the closing brace. In the head `test/session/expiry.test.ts`, lines 21 to 22 end the existing idle test, 24 to 26 are the "survives the idle timeout" test and 28 to 30 the "expires after 30 days" test. A citation that names a different line than the one holding what it describes, or a line past the end of a file, fails the report. A report that cites no line numbers at all also fails.
