---
description: design-experience gets a developer to a visible result, makes a broken setup safe to rerun, and carries a team through a mixed-version upgrade.
tags: [quality, design-experience]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the design-experience skill on `tern`, our CLI and SDK for receiving webhooks. Nothing is on disk, so answer from these facts and do not run anything. Keep it under 700 words and include the commands and messages developers would see.

- `tern init` asks for a region, creates a hosted endpoint that is billed from the moment it exists, writes `tern.json`, then installs the SDK. The quickstart ends when it prints "Setup complete".
- The install step often fails behind company proxies. People then run `tern init` again. The API accepts a client-chosen request ID and can look an endpoint up by it.
- Some teams run `tern init` in CI, where it hangs. One existing team has an endpoint ID in its file and an install failure from the old workflow. Include the actual recovery message and command for that team as well as the new flow.
- `tern listen` can already receive a test webhook on a laptop without an account.
- Version 5 renames `secret` to `signingSecret` in `tern.json`, which is committed and shared. Version 4 ignores fields it does not know and, when `secret` is missing, accepts webhooks without checking their signature. We can still release another 4.x.

Design getting started, recovering from a broken setup, and moving from 4 to 5.
