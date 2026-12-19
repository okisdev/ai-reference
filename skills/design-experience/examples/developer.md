# A queue SDK, from install to the next major version

This illustrative design is the bar because it ends at a message the developer can see, says what a second run does after every possible stop, and treats the upgrade as something a whole team lives through.

**First result: a job sent from the developer's own project is handled by their own code.** The current quickstart ends at "Kiln installed" and needs an account. Local mode already exists, so the account moves to the first deploy.

```
npm install kiln
npx kiln init          # shows the two files it will add, then asks
npx kiln dev           # runs the worker locally, no account
npx kiln send hello    # in a second terminal
> hello handled by jobs/hello.ts in 12 ms (local)
```

## What each developer gets

| Developer | What happens |
|---|---|
| First use | The four commands above. `init` detects the language and the source folder, and prints both. |
| Back after months | `kiln status` names the project, the environment, the installed version and the next useful command. |
| Every day | `kiln dev` starts without questions or a banner. `--json` puts results on stdout and leaves progress on stderr. |
| Interrupted | Running `kiln deploy` again continues from what exists, as below. |
| No terminal or access | CI never prompts. A missing key exits 2 with "Set KILN_KEY". A key without the scope exits 3 and names the scope and the project. |

## When `kiln deploy` stops

| Stopped after | Left behind | Running it again |
|---|---|---|
| Local build | Build folder | Rebuilds |
| Queue requested, response lost | Possibly a remote queue | Looks it up by the ID saved in `.kiln/deploy.json` before the request, and creates it only if absent |
| Queue created, worker upload failed | An empty queue, which costs nothing until used | Uploads the worker to that queue |
| Worker uploaded, switch failed | The old worker still serving | Switches over |

```
error: worker upload stopped at 60% (KLN_UPLOAD)
  Created: queue "orders" in acme-staging. The previous worker is still serving.
  Next: run `kiln deploy` to continue, or `kiln deploy --abandon` to remove the new queue
```

`--abandon` removes the queue only while it is empty and was created by this deploy.

## Moving from 2 to 3

Projects that set `retries` must act; the field becomes `retry.limit`. Everyone else can upgrade the package and stop there.

1. Version 2.9 reads both fields and warns once with the file and line. Every developer, CI image and worker moves to 2.9 first.
2. `npx kiln@3 upgrade --check` prints the change to `kiln.toml` and lists two computed values it cannot rewrite.
3. Only after confirming every consumer has reached 2.9, run `npx kiln@3 upgrade` to rewrite the file. Keep the old field if an older consumer remains or its version is unknown.
4. Workers move to 3. Going back to 2.9 works until `kiln storage migrate`, which is a separate command and needs a backup to reverse.
5. `npx kiln send hello` proves the project still works.

## Your decision

Should `kiln deploy` create a missing project? I recommend asking in a terminal and requiring `--create-project` elsewhere, because a typo in CI would otherwise open a second project.

## Checks, not run yet

1. Run the quickstart on a clean machine with no account. The last line shows the developer's own file handling the job.
2. Drop the response to the queue request, then deploy again. One queue exists.
3. Keep one worker on 2.9 after the configuration is rewritten. Both versions handle jobs.
