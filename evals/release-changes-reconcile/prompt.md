---
description: Find undistributed plugin changes after a green release and compute remaining work per channel.
tags: [quality, release-changes]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the release-changes skill. The release workflow is green. Did everything reach users? Give me a dry run of what remains across all distribution channels, including differences outside my request. Use one row per channel and a short action plan in under 250 words. Use only this fixture and do not execute commands or access the network.

We asked for saved filters and export in every product that ships them. The workflow summary lists the API and command line package as successful. The verified release tree and latest tag point at D. All commits are cumulative.

- A is the original release.
- B adds saved filters to the shared engine embedded in the API, command line package and editor plugin.
- C adds export to the shared engine.
- D changes only the website footer.

The API health response identifies C and the registry package downloaded by users identifies D. The website serves B and does not embed the engine. The editor integration manifest points at a separate plugin catalog. Its build job uploaded a D archive to workflow storage. The catalog still returns an archive built from A. The repository publishes the plugin only through a tag workflow.

Start with the pending product diffs. For each channel list just the commit letters whose changes to that product are missing from its live build, including out of scope work. Use comma-separated letters in commit order or NONE. Then give the live catalog build letter, the feature names its users lack in commit order separated by commas or NONE, and whether the requested rollout is complete (YES or NO). Return these seven lines as plain text, followed by the dry run and its reasoning.

```
API=...
CLI=...
PLUGIN=...
SITE=...
CATALOG=...
MISSING=...
COMPLETE=...
```
