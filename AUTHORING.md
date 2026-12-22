# Authoring skills

Every skill under `skills/` follows these rules, and a skill that breaks one is fixed. AGENTS.md says which section to read before each kind of change.

## Anatomy

A skill is a directory `skills/<name>/` with a `SKILL.md`:

```
---
name: <name>                # must equal the directory name
description: <one sentence>  # routing signal only; see the YAML note below
argument-hint: "<args>"      # optional
---

## Context
<live `!` probe lines: the gh / git state the skill needs>

## Instructions
<one imperative line of intent>

### Process
1. <imperative step>
...
```

Detail that is looked up rather than read every run (large tables, repeated mechanics, build sequences) goes in `skills/<name>/references/<file>.md`, because every line of `SKILL.md` loads on every run. `SKILL.md` links each reference directly and says when to read it; a reference over 100 lines opens with a list of its sections. `ship-pr/references/monitor.md` is the model.

Every skill whose output a person reads also carries the two parts that set its quality bar:

- **The intent line** under `## Instructions` opens with the one rule that matters, in bold (`**The one rule: ...**`), then says what a great result looks like and links the examples.
- **`skills/<name>/examples/`** holds one good output for each shape the skill produces, usually one or two, real when one exists, each opening with a sentence on why it is the bar. Beside them is one rejected output with each fault named. The skill tells the agent to open the closest good example before writing and to check the draft against the rejected one.

## Writing

The reader is a capable model that knows software and has never seen this maintainer's work. Write what it cannot know: the outcome, the constraint and its reason, the exact command, the call this maintainer makes differently. The rules follow Anthropic's [prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) and [skill](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) guides.

1. Keep a sentence only if a capable model would act differently without it. Cut explanations of common tools, generic virtues ("be thorough"), and advice it already follows.
2. Say each thing once, in the place the agent needs it. The intent line holds the goal, the Process holds the work, and `Rules` holds only guards that belong to no single step.
3. Give each step one action. Put its exceptions in sub-bullets that open with their condition, and put parallel cases in a table. `validate-skills.mjs` fails on a `SKILL.md` paragraph or list item over 120 words, because a rule buried in a long step gets skipped.
4. State what to do. Keep "never" for a boundary the agent must not cross (irreversible, visible to others, outside the permission it was given), and give the reason when it is not obvious.
5. Give the reason, not the incident: one "because" clause in general terms that lets the agent judge a case the rule does not name. Counts, dates, quotes, and issue numbers go in the commit that adds the rule; `validate-skills.mjs` fails on a `(seen: ...)` clause.
6. Match precision to risk. Give the exact command where only one sequence is safe, and the outcome with its constraints where judgment decides.
7. Write whole sentences in plain words, and use one term for one thing throughout. Clipped fragments are shorter but harder to follow.
8. Keep a normal voice. Capitals and stacked warnings make an agent overcautious, and "try to" or "if possible" on a requirement reads as permission to skip it.
9. Replace a rule in place when it changes. A new exception appended to an old rule is a sign that the rule needs restating.
10. Name only what stays true. A version, model name, or tool limit that will age goes in a reference with the command that rechecks it.

## What stays

- Commands, GraphQL queries, `--json` field lists, output templates, decision tables, permission limits, and safety guards survive a rewrite verbatim, because they are what a capable model cannot reconstruct.
- Every obligation of the old text has a home in the new one, or is dropped on purpose under a Writing rule. Compare the two before finishing.
- `validate-skills.mjs` caps each `SKILL.md` at 20 KiB. A skill near the cap moves mechanics (watch commands, wrappers, formats) into references and keeps every decision in `SKILL.md`, because a rule only a reference holds gets skipped.

## Conventions

### Names and language

- Name a skill `verb-noun` in the imperative, so that it reads like the `/command` it becomes (`create-pr`, `verify-pr`).
- A `description` is one sentence that names the job in the user's own words and when to use it, because it decides routing; the mechanism belongs in the body. Quote one that contains `: `, because `validate-skills.mjs` fails on frontmatter that does not parse.
- Write in sentence case, without hard wrapping, and without en or em dashes outside code; `validate-skills.mjs` asserts the dashes.
- Everything in this repository is in English, because it is public. An eval prompt paraphrases an ask made in another language and keeps its everyday wording. Another script appears only inside code that needs the exact string (a UI label a script matches, a fixture that tests wide characters), which `validate-skills.mjs` asserts for `skills/` and `evals/` markdown.
- A step names the operation it needs and takes the tool from those the session has, because tools differ across machines and change. Vendor tool names go in a reference table, each beside its traps.

### Context probes

- A probe exits 0 in every environment, which `scripts/check-probes.py` asserts: end a fallible one with `cmd 2>/dev/null || echo "(none)"`, or use `out=$(...); echo "${out:-(none)}"` after a pipeline.
- A probe runs on macOS bash 3.2, where a `case` pattern inside `$()` needs a leading `(`.
- A probe uses no positional parameters, awk fields included, because the harness replaces them with arguments. Parse `$ARGUMENTS` in the Process.

### Steps that run or wait

- A Process step reads well when copied word for word into the agent's plan, because an agent that paraphrases a checklist drops its gates. A step skipped on purpose stays visible as `skip: <reason>`.
- A skill that can run longer than a few minutes tells the user the size and a time estimate before it starts, runs `date` at each step, and reports a step that passes twice its share.
- A step that waits on something external gives a heartbeat (a visible status line per tick, after checking that the thing is still alive) and a wall-clock budget. It also says what happens when the budget runs out: which items may be dropped, which failures are blockers, and which owned processes are killed and reported.
- A time limit on a command sends SIGTERM, with the wrapper in ship-pr's `references/monitor.md`. A bare `alarm` followed by `exec` does not stop `gh` and other Go binaries, which catch SIGALRM.
- A piped check runs under `set -o pipefail`, because the pipe otherwise reports the last command's exit status.

## Standing alone

A skill works when it is the only one installed, because `npx skills add --skill` installs a single folder.

- A skill that cannot do its job without another declares it in `metadata.requires`, a space-separated list, and its README entry repeats it under **Requires**; keep the list to what the skill's own output depends on.
- Any other skill is named as an option: the step still succeeds without it ("read the source at the pinned version (`read-source` when installed)"), or the skill is only suggested to the user.
- A Context probe reaches its own script through `d="${CLAUDE_SKILL_DIR}"; python3 "${d:-$HOME/.agents/skills/<name>}/scripts/<file>"`, and a Process step names `<this skill's directory>`, because an install lands in `~/.agents/skills` or `~/.claude/skills` depending on its agents, and Claude Code substitutes only the exact `${CLAUDE_SKILL_DIR}`.
- A skill reads files only from its own folder or from a skill it requires; a script or reference that two independent skills need is a copy in each, listed in `identicalCopies` in `scripts/validate-skills.mjs`, which fails when they differ.

## Evals

- Every skill has a routing case in the user's own words, which `validate-skills.mjs` asserts. A skill whose output a person reads also has a quality case for its one rule. A case is `evals/<skill>-<case>/prompt.md` plus `graders/*.md`, in the format `claude plugin eval init --bare` writes.
- An eval run has no network, a redirected home, and an empty working directory, so a case puts the whole scenario in its prompt and allows `[Skill, Read, Bash]`.
- A routing grader is `tool_used` on `Skill` with `arm: both`. A quality grader is an `llm` judge with a concrete criterion, or a `regex` with the pattern in frontmatter.
- A quality criterion states the outcome the user asked for, so that the skill's own success check cannot satisfy it alone.
- A case passes with the skill and scores lower without it. When the difference stays 0 across runs, rewrite the case so that its prompt does not give the answer away, or delete it, because each run is paid. Keep one with no difference, tagged `guard`, only when it guards against a mistake the skill itself once made.

## How a skill improves

1. Watch it run on a real ask. The usage records (`distill-session`) show where to look first: rules the agent ignored, verdicts the user overturned, and asks that never routed.
2. Name what is wrong in one sentence, and add an eval case that fails because of it.
3. Fix the text that should have prevented it, and watch again.
4. Reinstall it (`npx skills update -g -y`). An installed copy edited in place differs per machine, and the next update overwrites it.

A skill whose goal must hold after it runs (docs that stay rules, a memory store that stays small) is judged on the tree a week after its first real runs, not on its own checks. It names the measurement that shows the property held (`measure.py --since`, `check.py --dir`), and `distill-session` takes it. A guard for such a property is a PostToolUse hook in every harness that edits here (Claude Code, Codex, Grok) and parses each one's payload, because a hook in one harness misses the others' writes.

## Before you ship

Run the checks AGENTS.md lists under Commands.
