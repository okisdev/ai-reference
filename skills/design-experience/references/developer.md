# SDK and CLI journeys

Defaults to look up while designing step 9. The five people from step 4 are here too: someone trying the tool, someone back after months, someone running it fifty times a day, a run stopped halfway, and a machine or person without access.

## First result

- Write the quickstart as the shortest set of commands that works on a clean machine, with the supported runtime versions stated first. Include imports, project values, environment, expected output and a verification command. During implementation run the snippet against the distribution a user can install. For a design identify the check as pending.
- End at an effect in the developer's own project: a delivered event, a returned row. An installed package or a printed version is a checkpoint.
- Allow a local or test mode before an account, a card or a production key where the product permits it. Make the mode visible in the output and the switch to live explicit.
- Keep concepts, error codes and defaults consistent across SDKs. Use the host language's conventions for names, completion, async operations and batching. Compare the number of calls to achieve the same result in each language.
- Detect the project before asking about it. Show what was detected, and accept a flag for each answer.
- Show every file that will change before writing. Preserve existing configuration, and stop on a conflict with the lines to add by hand.

## Every command

| Concern | Default |
|---|---|
| Output | Results on stdout, progress and diagnostics on stderr, a stable machine-readable format behind a flag |
| Exit | Zero only when the requested outcome happened; documented nonzero codes for failures a script handles differently |
| No terminal, or CI | Never prompt. Name the missing flag or variable and exit nonzero |
| Secrets | From an environment variable, stdin or the system's credential store, because arguments reach shell history and process lists. Redact them in output |
| Context | Name the account, project and environment before changing anything remote |
| Destructive action | A preview, then a confirmation in a terminal or an explicit flag elsewhere |
| Frequent use | Completion, remembered project context, quiet output, no repeated banner |

## Stopping halfway

Write down each step's effect in order, local and remote. For each one decide how a second run recognizes that it is done. Persist an intent identifier before a remote create and keep the returned resource identifier when available, so that a lost response can be looked up rather than created again. A rerun resumes by checking what really exists, not only its own record. Undo only what this run created and nobody has used since. When nothing can be undone, print what remains and the command that removes it.

## Errors

Four parts, in this order: what failed with safe context, what was already changed, the next command, and a stable code to search for. For a rejected credential, name the account and the missing scope without printing the key. In an SDK, expose the code, whether a retry is safe and the request ID as fields, so that callers never match on message text. Retry automatically only an operation that is safe to repeat.

```
error: cannot create queue "orders" (KLN_SCOPE)
  Key "ci-deploy" in project acme-staging can read queues but not create them.
  Unchanged: kiln.toml, acme-staging
  Next: ask a project admin for the queues:write scope, then run `kiln init` again
```

## Upgrade

1. Say who must act and who can ignore the release. Give the replacement for each thing removed.
2. Warn in the version before the removal, with the call site and the replacement, once per process rather than once per call.
3. Preview changes to code and configuration. Change only what is certain and list what needs a person.
4. Plan for the mixed period. A teammate, a CI image and a deployed service will run the old version while one laptop runs the new one. Keep shared configuration and data readable by all supported versions. Rely on an old client's refusal only if that released build already enforces the minimum version.
5. Separate the package upgrade from a one-way data or configuration change. Name the last point at which installing the old version still works, and what to restore after it.
6. Verify with the command from the first result, in the developer's own project.

Someone who skips several releases needs one path from their version to the current one, with the changes that cancel each other out already removed.
