# Rejected handoff

> I reset the busy checkout, popped the latest stash, kept upstream for every conflict, staged everything and pushed the merge. Tests passed, so I deleted the topic.

Why each part fails:

- `reset the busy checkout`: it destroys the other owner's edits.
- `popped the latest stash`: the stash is shared, and its top entry may belong to another checkout.
- `kept upstream for every conflict`: choosing one side hides the behavior the other side lost.
- `staged everything`: it collapses the line between staged and unstaged work and admits unrelated files.
- `pushed the merge`: neither the commit nor the push was authorized.
- `Tests passed, so I deleted the topic`: passing tests show neither authority to delete nor that the destination contains the branch.
