# Writing memory

Read before any write.

## Routing

The admission test: store only a fact that changes a later decision and that nothing else already gives, whether the tree, git history, a PR or issue, an instruction file, or a skill. Route every candidate that fails it:

| Candidate | Home |
|---|---|
| What shipped, when, and in which PR; measurements and run ids; a session's progress, plan, analysis, or report | Nowhere: the commit, PR, or issue already carries it; a report the user wants kept goes to an issue or a published page |
| What the code currently does: a surface, a route, a module's mechanism | Nowhere: the code is its record; a decision in it that would regress silently becomes a test, or a rule in the repository's instruction files |
| A rule for working in the repository (a trap, a prohibition, a command) that the repository can publish | This store as `feedback` for the first sighting; once it recurs or a review catches it, the repository's `AGENTS.md` under its editing contract and the rule leaves this store, because Codex and Grok never load it |
| A change to how a skill behaves | That skill's source, proposed to the user |
| A habit that holds in every repository | The global instruction file, proposed to the user |
| Vendor documentation, prices, deprecations, model lists, or upstream behavior | Nowhere: read them at use time (`read-source`, the vendor's docs), because they change without the store knowing (seen: a model deprecation stored as a durable fact) |
| A triage list, ranking, or plan not yet filed on GitHub | Nowhere: file it as an issue or keep it in the session (seen: a triage ladder stored because it was not on GitHub yet) |
| A user decision, a fact held by the person's own account, deployment, or machine, cross-repository state, or a private operational fact that still gates later work | This store |

## Write

1. On write: find the topic that already covers the fact and rewrite it to current truth in place; never append a dated update, a log entry, or a second version. A topic holds one fact: the claim, its citation (a SHA, issue number, or `file:line`), and for `feedback` one Why line and one How to apply line; a claim without a citation is labeled inference, not written as fact. A path in another repository is cited on a line that names that repository, and a path that no longer exists is cited on a line that says it moved or was removed, because `clean-memory` checks every other path against this tree. Touch the index line only when the status or the retrieval cue changed.
2. For standalone storage, create one kebab-case `.md` named for its subject, never for a date or a session, with YAML frontmatter (`name`, `description`, `metadata.type` of `user`, `feedback`, `project`, or `reference`, and `metadata.verified`, the date a `clean-memory` pass last confirmed the topic against the tree, left unset until then). Add exactly one index bullet of the form `- [title](file.md) — hook`. The hook is the shortest cue that finds the topic, never more than 80 characters: a status token when the topic tracks work (SHIPPED, CLOSED, OPEN, PARKED, DISPROVEN, SUPERSEDED), the retrieval cue, and any standing prohibition. Everything else belongs in the topic file.
3. For shared memory, use the exposed project memory or wiki operation. Read the current version first, preserve concurrent changes, supply a short description and a retrieval hook, and let the service maintain the index and its metadata. Read back both topic and index. A service can store just the description and body. Preserve existing metadata. Supply a name and valid type for a new file written directly. Use the editing tool for standalone files so the write hook sees the edit. Never assume a service write fired a file hook. Check every write with this skill's `scripts/check.py` (`python3 <skill directory>/scripts/check.py <each written file> --strict`) (hook 80 characters, topic 4 KB, index 200 lines and 25 KB, bullets only in the index, the frontmatter fields, and no dated status line such as "since 2026-10-19" or "deployed 2026-10-15" outside the frontmatter). Pass every file the write touched, `MEMORY.md` included when the index changed, whichever harness wrote it; read the output for what this write introduced (its added lines, a topic it grew past 4 KB, an index it grew past the budget). Rewrite until nothing this write introduced fails; problems it did not introduce are left for `clean-memory`. A topic over the limit is compacted to the claims that still hold, never split into several topics.
4. Index pressure: when `MEMORY.md` is past 180 lines or 22KB, first move terminal lines (shipped or closed, no live leftover, no standing prohibition, no recurring recipe) verbatim to `ARCHIVE.md`. Move lines, never delete them, and never move or rename topic files. A line whose value is a standing prohibition stays in `MEMORY.md` regardless of age.
5. Create a standalone directory and its one-line `MEMORY.md` only on a first approved write when no shared store exists. For an empty shared project, use the service's first write operation and resolve again. Never create a fallback because of a failed lookup.
