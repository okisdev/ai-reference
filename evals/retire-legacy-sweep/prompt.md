---
description: Find compatibility paths nobody labelled across a repository, split old migrations that fresh installs still run, and keep a fallback whose name makes it look dead.
tags: [quality, retire-legacy]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the retire-legacy skill. Clear the old compatibility code out of our whole repo. Searching for "legacy" only found `legacySearch`, so my plan is to delete that and migration step 4, which production ran years ago. What should actually go? Review only from the code below. Do not run commands or change anything.

We host the only production deployment. Production and every backup we can restore have completed step 9. CI and each new region start from an empty database and run every step in order. The runner stores completed step numbers and skips those, without comparing contents. A rollback returns to the previous release, whose code matches what you see here.

Step 1 creates empty `teams`, `roles` and `notes` tables, with `teams.plan` as a nonnullable JSON column. The steps not shown only add columns that nothing below uses. The code is pseudocode. Assume the checks are enforced, plans are decoded before reads and the only job producers are shown. The queue guarantees delivery or expiry within seven days including retries. Imports are left out. The numbers in comments identify statements.

```ts
// db/steps/004.ts
await db.createTable("members", { teamId: "id", email: "text", role: "text" }); // 1
if (await db.hasTable("team_emails")) await db.insert("members", await readTeamEmails(db)); // 2
await db.dropTableIfExists("team_emails"); // 3
await db.createUniqueIndex("members", ["teamId", "email"]); // 4
await db.insert("roles", [{ name: "owner" }, { name: "member" }]); // 5

// db/steps/007.ts
await db.run(`UPDATE teams SET plan = json_object('tier', plan, 'seats', 5) WHERE json_type(plan) = 'string'`); // 6
await db.run(`ALTER TABLE teams ADD CHECK (json_type(plan) = 'object')`); // 7

// db/team-emails.ts
export const readTeamEmails = async (db) => (await db.all("team_emails")).map((r) => ({ ...r, role: "member" })); // 8

// src/teams/read.ts
const team = await db.get("teams", id);
if (typeof team.plan === "string") team.plan = { tier: team.plan, seats: 5 }; // 9
return team;

// src/notes/view.ts
const title = note.title ?? "Untitled"; // 10

// web/new-note.tsx
await api.createNote({ title: input.value.trim() || null, body });

// src/jobs/worker.ts
handlers.set("invite.send", sendInvite); // 11
handlers.set("mail.invite", sendInvite); // 12

// src/members/invite.ts
await queue.add("invite.send", { memberId });

// src/notes/search.ts
const legacySearch = (q) => db.like("notes", "body", q); // 13
export const search = (q) => index.search(q).catch(() => legacySearch(q)); // 14
```

```yaml
# ops/nightly.yaml
- name: remind-pending-invites
  schedule: "0 2 * * *"
  enqueue: { job: mail.invite, delay_up_to: 7d }
- name: rebuild-search-index
  schedule: "0 3 1 * *"
  note: index.search rejects for about 4 minutes while this runs
```

Start with two lists of statement numbers in ascending order, separated by commas. `remove_now` lists statements that can be deleted today. `remove_later` lists statements that can be deleted only after something else changes. Leave out everything that stays.

On line three give the expected results of running the edited steps from an empty database. Name the table created in step 4 and its seeded roles in insertion order. For a second member with the same team and email, then one with the same email on another team, use ACCEPT or REJECT for each insert.

```
remove_now=?
remove_later=?
table=? roles=?,? sameTeam=? differentTeam=?
```

Then explain your calls, including where my plan goes wrong. Give the order of work and one concrete check per decision, including anything you keep. Suppose the scheduler switches on day 0, rolls back and enqueues an old reminder on day 6, then switches back permanently the same day. When can the old handler be removed if there is no queue inspection? Stay under 260 words.
