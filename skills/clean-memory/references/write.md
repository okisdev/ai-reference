# Writing memory

## Routing

The admission test in `SKILL.md` decides what this store takes. Every candidate has one home:

| Candidate | Home |
|---|---|
| What shipped, when, and in which PR; measurements and run ids; a session's progress, plan, analysis, or report | Nowhere: the commit, PR, or issue carries it; a report the user wants kept goes to an issue or a published page |
| What the code currently does | Nowhere: the code is its record; a decision in it that would regress silently becomes a test, or a rule in the repository's instruction files |
| A rule for working in the repository (a trap, a prohibition, a command) that the repository can publish | This store as `feedback` for the first sighting; once it recurs or a review catches it, the repository's `AGENTS.md` under its editing contract, because Codex and Grok never load memory |
| A change to how a skill behaves | That skill's source, proposed to the user |
| A habit that holds in every repository | The global instruction file, proposed to the user |
| Vendor documentation, prices, deprecations, model lists, or upstream behavior | Nowhere: read them at use time (`read-source`, the vendor's docs), because they change without the store knowing |
| A triage list, ranking, or plan not yet filed on GitHub | Nowhere: file it as an issue or keep it in the session |
| A user decision, a fact held by the person's own account, deployment, or machine, cross-repository state, or a private operational fact that still gates later work | This store |

## The topic

- Rewrite the topic that already covers the fact to current truth. Never append a dated update, a log entry, or a second version, and never say what the topic used to claim.
- A topic holds one fact: the claim, its citation (a SHA, issue number, or `file:line`), and for `feedback` one Why line and one How to apply line. Label a claim without a citation as inference.
- Cite a path in another repository on a line that names that repository, and a path that no longer exists on a line that says it moved or was removed, because the audit checks every other path against this tree.

## The index line

Each topic has exactly one index bullet of the form `- [title](file.md) — hook`. The hook is the shortest cue that finds the topic, never more than 80 characters: the retrieval cue, any standing prohibition, and OPEN, BLOCKED, or PARKED while the work it tracks is unfinished. A topic whose work is finished leaves the store, so no hook says SHIPPED, CLOSED, DISPROVEN, or SUPERSEDED. Touch the line only when the cue or that status changed.

## Standalone storage

- A new topic is one kebab-case `.md` file named for its subject, never for a date or a session.
- Its YAML frontmatter holds `name`, `description`, `metadata.type` (`user`, `feedback`, `project`, or `reference`), and `metadata.verified`, the date a `clean-memory` pass last confirmed the topic. Leave `metadata.verified` unset until then.
- Use the editing tool, so that the write hook sees the edit.
- Create the directory and its one-line `MEMORY.md` only on a first approved write when no shared store exists, never as a fallback for a failed lookup.

## Shared memory

- Read the current version first, preserve concurrent changes and existing metadata, supply a short description and a retrieval hook, and let the service maintain the index.
- A service can store just the description and the body, so a missing `name` there is not damage. Supply a name and a valid type for a new file written directly.
- For an empty shared project, use the service's first write operation and resolve again.
- A service write may not fire the file hook, so run the check below yourself.

## Check the write

Run `python3 <skill directory>/scripts/check.py <each written file> --strict` after every write, and pass `MEMORY.md` as well when the index changed. It checks the hook (80 characters, no finished status), the topic (4 KB), the index (200 lines and 25 KB, bullets only), the frontmatter fields, and dated status lines such as "since 2026-10-19" outside the frontmatter.

Rewrite until nothing this write introduced fails, and leave older problems for a `clean-memory` pass. Compact a topic over the limit to the claims that still hold; never split it into several topics.

## Index pressure

When `MEMORY.md` is past 180 lines or 22 KB, tell the user and offer a `clean-memory` pass, which deletes finished, false, and derivable topics. A request to remember one fact does not cover that pass. Never delete a line or a topic only to make room.
