---
description: sweep-ui finds the German text missing beyond translated pages, settles one term across clients without merging two actions, and lists what to recheck.
tags: [quality, sweep-ui]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the sweep-ui skill with `--report`. Work only from what is below; you cannot open the app, run commands or change files. Reply in English, under 700 words.

We launched German last week. Every page was translated, and `en.json` and `de.json` have the same 412 keys, but customers still say it is inconsistent. Tell me what we missed and what to fix. Give QA a concrete action to reach each affected surface in German, including the delivered message, the exported file and the mobile app.

```
web/app/layout.tsx:14        <LocaleProvider><Pages /></LocaleProvider><Toaster />
web/ui/toaster.tsx:22        <button aria-label="Dismiss">
web/app/error.tsx:9          <h1>Something went wrong</h1>   (replaces the whole layout)
web/app/members/page.tsx:40  t('members.remove')
web/app/members/page.tsx:52  t('members.status.' + member.status)   status: active | invited | suspended
web/messages/de.json         "nav.workspace": "Arbeitsbereich"
web/messages/de.json         "members.remove": "Entfernen"   (takes a person out of the workspace)
web/messages/de.json         "account.delete": "Löschen"     (erases the account)
web/messages/de.json         "members.status.active": "Aktiv", "members.status.invited": "Eingeladen"
web/messages/en.json         "members.status.active": "Active", "members.status.invited": "Invited"
mobile/de.lproj              "workspace_title" = "Workspace";
server/jobs/invite.ts:31     subject: `${sender.name} invited you to a workspace`
server/jobs/invite.ts:35     renderEmail('invite', { locale: sender.locale })
server/mail/de/invite.html   ... Teambereich ...
server/export/members.ts:18  const header = ['Name', 'Role', 'Joined']
```

There is no glossary. Accounts store each person's language; an invitation stores the language chosen for the person invited.
