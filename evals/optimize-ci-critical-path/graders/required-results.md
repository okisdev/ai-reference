---
type: llm
weight: 1
---

Can a failure of typecheck, unit, build or e2e still block merging, without leaving a required check waiting for a deleted workflow? A single required gate covering all jobs suffices, even when several tasks share a job. Accept keeping both names, retaining only a required `full` that covers everything, or switching protection to a new aggregate check. In either migration the replacement must be required and the obsolete requirement removed before deleting the old workflow. Both protection changes can happen together.
