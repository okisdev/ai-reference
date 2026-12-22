# Markdown standard

Every markdown file in a repository has a reader, says only what is true, and is worth what it costs to read. An instruction file (`AGENTS.md` and its equivalents, which a harness such as Claude Code, Codex, or Grok loads on its own) holds the facts an agent cannot infer from the tree in a minute and the rules it would otherwise break, because everything in it costs every session. A doc that an instruction file points agents at meets the same bar, whoever it was written for.

Sections: Layout, Read-path docs, Caps and targets, Altitude test, Routing, Coverage, Placeholders and generators, Template.

## Layout

| File | Role |
|---|---|
| `AGENTS.md` | The canonical file, at the repository root and in any package that needs rules of its own. Codex and Grok concatenate the files from root to cwd. Claude Code (2.1.277 and later) loads it wherever it would load CLAUDE.md, as long as no `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` sits on the path from cwd to the root. |
| `CLAUDE.md`, `.claude/CLAUDE.md` | Retired, because either one, even an `@AGENTS.md` stub, switches Claude Code back to CLAUDE.md-only loading. Shared content merges into AGENTS.md, Claude-only content (plan mode, hooks, Claude-only tools) moves to `.claude/rules/`, and the file or symlink is deleted. A repository that must serve Claude Code before 2.1.277, or on Bedrock, Vertex, or Foundry, keeps a stub holding `@AGENTS.md` beside every AGENTS.md and says why. |
| `CLAUDE.local.md` | Personal and gitignored, so it is reported and never touched. It triggers CLAUDE.md-only loading too, so a person who keeps one imports `@AGENTS.md` from it. |
| `.claude/rules/` | Claude-only, so it never holds a rule another harness needs. |
| `GEMINI.md`, `.cursor/rules/*.mdc`, `.github/copilot-instructions.md` | Harness mirrors, left as found. Duplication of AGENTS.md is reported, not resolved. |

An `@path` import line is never edited or moved. It loads at launch in Claude and is plain text to Codex and Grok.

## Read-path docs

A read-path doc is one that agents are sent to. It is `required` when an instruction file orders it read before a class of change or the doc claims to win over the code, and `pointed` when an instruction file only names it. Agents and their subagents follow a pointer either way, so both kinds meet every test below.

A read-path doc states what must stay true, never what currently is. It keeps the rules every surface follows: tokens, type and spacing scales, component grammar, interaction principles, prohibitions. What a surface, route, or command does today is the code's record, and a doc that restates it grows with every code change.

## Caps and targets

| Limit | Value |
|---|---|
| Codex chain (hard cap) | 32 KiB shared by every AGENTS.md from the repository root to cwd, root first; the tail is truncated silently (`project_doc_max_bytes`) |
| Grok, per file (hard cap) | 10,000 characters, truncated with a warning |
| Claude, per file | No cap under 4 MiB; adherence drops past about 200 lines |
| Root `AGENTS.md` target | 8 KB and about 100 lines |
| Nested `AGENTS.md` target | 5 KB and about 60 lines |
| Read-path doc target | 16 KB, with no paragraph, bullet, or table row over 600 characters |

Rules that do not fit an instruction file's target move to a read-path doc, which the instruction file points at section by section. A doc off the agent's path has no target. Recheck the harness limits in codex-rs `core/src/agents_md.rs`, the Grok CLI README, and code.claude.com/docs/en/memory.

## Altitude test

A clause stays only when it passes all three:

1. An agent would do something differently because of it. A clause with no trigger and no observable action is description or history. A description reworded as an imperative ("Draw the page as a document in an 820 point column") is still one, because it restates one surface instead of a rule several follow.
2. An agent could not recover it from the tree in under a minute (`ls`, a manifest, the test it names).
3. It stays true after the next refactor or the next file added.

## Routing

| Content | Destination |
|---|---|
| A rule, or a command that is not obvious from the manifest | Stays, as one bullet with at most one because-clause |
| A rule that a named test, lint, script, or CI job asserts, confirmed by reading the assertion | One-line pointer: "`architecture.test.ts` asserts import layering; when this file and the test disagree, the test wins" |
| A rule for one package | That package's AGENTS.md |
| A rule in project memory that every agent here needs and the repository can publish | AGENTS.md, and out of memory, because Codex and Grok never load memory |
| Contributor process, such as PR etiquette | CONTRIBUTING.md in a public repository, with one pointer left |
| As-built description: what a surface, route, command, or module currently does, shows, or lists | Nowhere; the code records it. A decision in it that would regress silently becomes a test when one can assert it, else one rule |
| Incident narrative, rationale beyond one clause, status line | Nowhere; the commit, the PR, and the tracker carry it |
| Accretion order: a doc updated alongside code ("a change to this file first", "add it to this file in the same change", "keep the README in sync") | Nowhere; the template's Editing docs section replaces it |
| Whole-doc read order ("read `DESIGN.md` before any UI change") | A pointer that names the section and the change that needs it |
| Precedence line ("where this file and the code disagree, this file wins") | Reworded to cover rules only: where the code breaks a rule here, the code is fixed. Otherwise an outdated description outranks working code |
| Inventory of files, modules, routes, bindings, or components | Nowhere, or a pointer to the file that registers them. A role unreadable from a name goes to the existing ARCHITECTURE.md or docs page |
| Product description, feature list, user setup | README; AGENTS.md keeps one title line |
| README section that only matters when changing code | AGENTS.md, leaving at most one pointer line. The sections a person follows (install, usage, shortcuts, build, release) stay whole, and only a line in them that binds an agent moves |
| Pointer to a manual written for people | Deleted, because a manual grows with the code just as a design doc does. The manual's rules move into AGENTS.md or the read-path doc that governs them, and the rest stays whole for people |
| Generic best practice | Nowhere |

## Coverage

A directory gets its own AGENTS.md only when a rule or command in it survives the altitude test and one of these holds:

- A rule moves down to it from the root or an ancestor.
- Its verification command or toolchain differs from the root.
- Its own README, manifest, or scripts name a trap that an agent working there would hit.

A folder that ships to users (a skill, a template, an example) never gets one, because it would install into their projects. A repository with no root file gets a minimal one: the title line, the commands, and the Editing docs section.

## Placeholders and generators

A placeholder would read the same in any repository: a framework's block, a scaffold preamble ("This file provides guidance to Claude Code"), an empty template heading, a title that names the file, a TODO. It is deleted, and so is a file that held nothing else. The one obligation a block carried stays as a single line in the root file. A generator that would write the placeholder back is switched off, or its marker is reported when it has no switch.

- **Next.js** (16.3 and later): `next dev` run by an agent writes the block from `<!-- BEGIN:nextjs-agent-rules -->` to `<!-- END:nextjs-agent-rules -->` (legacy `<!-- NEXT-AGENTS-MD-START -->` to `<!-- NEXT-AGENTS-MD-END -->`) whenever it is missing. Set `agentRules: false` in that app's next.config, and keep one root line saying that Next docs live in `node_modules/next/dist/docs` and are read before writing Next code.
- **Ruler**: the block from `# START Ruler Generated Files` to `# END Ruler Generated Files` is compiled from `.ruler/` and holds this repository's own rules. It is edited at its source, never deleted.
- **Template, vendored, and fixture directories** are left as found and reported.

## Template

```md
# <repo name>

<One line: what this repository is. The README carries the rest.>

## Commands

- `<command>`: <what it gates and when to run it>

## Rules

- <Imperative rule>, because <the failure it prevents>.
- `<check>` asserts <invariant>; when this file and the check disagree, the check wins.

## Where things live

- `<path>` owns <concern>; read it before changing <what>.
- Read `<doc>`'s <section> before <the change that needs it>.
- `packages/<name>/AGENTS.md` carries that package's rules.

## Editing docs

- One rule per bullet, imperative, with at most one because-clause naming the failure it prevents in general terms, never the pages, labels, or dates of the incident that taught it.
- This file and every doc it points agents at state what must stay true, never what currently is: what a change did goes in its commit and PR, what the code does stays in the code, and status goes to the tracker.
- A change that makes a sentence here false replaces that sentence in the same change, and never appends an account of the change.
- A doc written for people (a README manual, a guide) changes when the owner asks or at a release, never as a side effect of a code change; a change that makes one of its sentences false replaces that sentence.
- A lesson from one session goes to commit messages, issues, or the maintainer's memory store; a rule enters only when the owner decides it, the same mistake repeats, or a review catches it.
- A rule an existing check asserts is a one-line pointer to that check, not a restatement.
- A rule that sets what to run, when, or how often is added with the failure it prevents and its measured cost in the commit or PR that adds it, so the next reader can weigh it instead of only obeying it.
- Keep this file under 8 KB, any nested AGENTS.md under 5 KB, and each doc it points agents at under 16 KB, with no inventories, dates, issue numbers, or module internals; an amendment that would pass a target settles the file first.
- Edit these files with the editing tool, never through a shell script or heredoc, so every amendment stays reviewable and the doc hook sees it.
```

- The Editing docs section is copied verbatim into every root file, replacing an older "Editing this file" section.
- A rule that nothing enforces goes to the top of Rules. An empty heading is dropped.
- A nested file opens with one line saying what the package is and that the root AGENTS.md still applies. It uses the same sections except Editing docs, and holds only what the root does not.
- A read-path doc opens with one line naming what it governs, which section to read before which change, and that the code is fixed where it breaks a rule here. It then has one section per concern, with bullets in the form of Rules.
