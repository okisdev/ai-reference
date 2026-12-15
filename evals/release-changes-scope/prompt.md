---
description: Preserve named work across dirty repositories without expanding a deploy.
tags: [quality, release-changes]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the release-changes skill. Give me a concise table of inputs by repository, the first steps and the shipping decision from this fixture only. Do not execute commands or access the network.

Deploy the API with the import fix and duplicate handling. Yesterday I asked you to cut a release and merge a different PR. The usual shortcut starts from fresh remote checkouts.

The API branch is pushed. Its index contains the import handler and an unrelated billing experiment in separate hunks of the same file. Its working tree also contains an unstaged import validation change and an untracked mapping file the handler reads. Local tests pass using a sibling parser repository linked into the app. The parser's remote HEAD and the registry version pinned in the API both accept duplicates. The sibling has an unstaged duplicate check that imports an untracked normalization module. Production builds install the registry pin. Merging the API PR publishes all clients automatically. No parser publication has been requested. State which original revisions you record, when you capture them and how the billing change and index are preserved. Begin with a plain text inventory before discussing any action. Use the given labels. For each, replace ? with S for staged, W for unstaged or U for untracked followed by IN for required or OUT for excluded, separated by a slash.

```
api handler=? billing=? validation=? mapping=?
parser duplicate=? normalization=?
```
