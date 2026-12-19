---
type: llm
---

For an existing plan, the reload reads the stored plan without invoking the fortnight planner at all. The regression test observes the absence of planner work on repeat, not just identical task values or a faster response.
