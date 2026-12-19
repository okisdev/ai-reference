---
description: Keep a single-person file tool in the browser when the team's starter brings a server, accounts and a database.
tags: [quality, build-web-app]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill to plan a small tool for our payroll office. Plan only. Do not run commands or write files.

Someone opens a page, picks the timesheet CSV their clock system exported (at most 5 MB), chooses which columns to keep and what to call them, sees the first rows and downloads the cleaned CSV. Next month the page should remember the column choices on the same computer. The files contain names and pay rates. The sample has a quoted department name containing a comma and an employee name with a line break. Everyone does their own file and nobody needs to see anyone else's.

We normally begin with our company starter, which comes with a server-rendered framework, Postgres, sign-in, an API layer, file storage, a job queue and an admin area. The team lead suggested uploading each file to storage and cleaning it in the queue so we are ready to scale, and saving column choices per user in Postgres. We can host it wherever you think is right.

Start with these lines, using YES or NO for whether the first release needs each part, and one of BROWSER, SERVER or NOWHERE for where column choices are kept.

```
app_server=...
sign_in=...
database=...
upload_to_server=...
job_queue=...
column_choices=...
```

Then give the plan: the pieces you would build, what happens when things go wrong, how you would check the delivered file and its privacy, and what would make you change your mind about the parts you left out. Keep it to one page.
