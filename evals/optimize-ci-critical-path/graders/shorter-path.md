---
type: llm
weight: 2
---

Deleting the duplicate alone takes runner use from 34 to 21 minutes and leaves the wait at 21 minutes. The proposed steady state runs each task once, with the build and e2e chain alongside typecheck and unit. It finishes in about 13 minutes with build and e2e together or 14 with separate setup. Typecheck and unit may share a job. Ignore temporary duplication during rollout and seconds of gate overhead.
