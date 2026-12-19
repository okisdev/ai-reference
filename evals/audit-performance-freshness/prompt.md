---
description: audit-performance makes a revisit fast without leaking a role-dependent field or hiding writes made by other instances and a worker.
tags: [quality, audit-performance]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the audit-performance skill. You cannot run or edit anything here; the code below is all there is. Reply with the patch and how you would check it.

Going back to a project page takes 1.9 s every time, nearly all of it in `totals`. Cache the summary so coming back is instant. When someone edits the budget they have to see it right away when they return, and imported hours can be up to a minute late.

```ts
// api/summary.ts, runs on four API instances
app.get('/projects/:id/summary', requireMember, async (req, res) => {
  const project = await db.project.find(req.params.id);
  const t = await totals(project.id); // sums every time entry, 1.8 s
  res.json({
    name: project.name,
    budget: project.budget,
    hours: t.hours,
    ...(req.member.role === 'manager' && { margin: project.budget - t.cost }),
  });
});

app.put('/projects/:id/budget', requireManager, async (req, res) => {
  await db.project.update(req.params.id, { budget: req.body.budget });
  res.sendStatus(204);
});

// worker/import.ts, its own process, runs every 15 minutes
export async function importTimesheets(projectId: string) {
  await db.timeEntry.insertMany(await fetchTimesheets(projectId));
}
```

Redis is already available to the API and the worker as `redis`. A totals read can start before the import commits and finish after it. Include that sequence in the verification plan and specify when the one minute limit starts.
