# SDK and CLI journeys

Defaults for step 9. The five people from step 4 are here too: someone trying the tool, someone back after months, someone running it fifty times a day, a run stopped halfway, and a machine or person without access.

## First result

- Write the quickstart as the shortest set of commands that works on a clean machine and ends at an effect in the developer's own project, such as a delivered event or a returned row. An installed package or a printed version is only a checkpoint.
- Allow a local or test mode before an account, a card, or a production key where the product permits it. Make the mode visible in the output, and make the switch to live or paid resources explicit.
- Detect the project before asking about it. Show what was detected, and accept a flag for each answer.
- Show every file that will change before writing. Preserve existing configuration, and stop on a conflict with the lines to add by hand.

## Every command

- **No terminal, or CI:** never prompt. Name the missing flag or variable and exit nonzero.
- **Secrets** come from an environment variable, stdin, or the system's credential store, because arguments reach shell history and process lists. Redact them in output.
- **Remote changes** name the account, project, and environment first.
- **A destructive action** previews, then asks for a confirmation in a terminal or an explicit flag elsewhere.

## Stopping halfway

Write down each step's effect in order, local and remote, and decide how a second run recognizes that it is done.

- Persist an intent identifier before a remote create, and keep the returned resource identifier when there is one, so that a lost response can be looked up instead of created again.
- A rerun resumes by checking what really exists, not only its own record.
- Undo only what this run created and nobody has used since. When nothing can be undone, print what remains and the command that removes it.

## Errors

Give four parts, in this order: what failed with safe context, what was already changed, the next command, and a stable code to search for.

```
error: cannot create queue "orders" (KLN_SCOPE)
  Key "ci-deploy" in project acme-staging can read queues but not create them.
  Unchanged: kiln.toml, acme-staging
  Next: ask a project admin for the queues:write scope, then run `kiln init` again
```

## Upgrade

1. Say who must act and who can ignore the release.
2. Warn in the version before the removal, with the call site and the replacement, once per process rather than once per call.
3. Preview changes to code and configuration. Change only what is certain, and list what needs a person.
4. Plan for the mixed period, when a teammate, a CI image, and a deployed service run the old version while one laptop runs the new one. Keep the old representation in shared configuration and data until every supported client can read its replacement. Rely on an old client's refusal only if that released build already enforces the minimum version.
5. Separate the package upgrade from a one-way change to data or configuration. Name the last point at which installing the old version still works, and what to restore after it.
