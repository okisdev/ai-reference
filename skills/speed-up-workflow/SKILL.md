---
name: speed-up-workflow
description: Find where development time goes across agent sessions, local checks, builds, CI waits and releases when work feels slow, every change means a long wait, or agents keep rerunning the whole suite.
argument-hint: "[path] [--days N] [--all] [--since <date>]"
---

## Context

Repository: !`git rev-parse --show-toplevel 2>/dev/null || echo "(not a git repository)"`
Instruction lines that order a run: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)(AGENTS|CLAUDE|CONTRIBUTING)\.md$' | head -20 | xargs grep -nE '(test|check|verify|typecheck|lint|build)' 2>/dev/null | grep -iE 'every|each|after|before|always|gate' | cut -c1-200 | head -12); echo "${out:-(none)}"`
Check scripts: !`out=$( { test -f package.json && jq -r '.scripts // {} | to_entries[] | select(.key | test("test|check|verify|typecheck|lint|e2e")) | .key + ": " + .value' package.json 2>/dev/null; grep -E '^(test|check|verify|full|lint)[A-Za-z_-]*:' Makefile 2>/dev/null; } | head -10); echo "${out:-(none)}"`
CI workflows: !`out=$(ls .github/workflows 2>/dev/null | head -10 | tr '\n' ' '); echo "${out:-(none)}"`
Session transcripts: !`d="$HOME/.claude/projects/$(pwd | sed 's/[^A-Za-z0-9]/-/g')"; out=$(ls "$d" 2>/dev/null | grep -c 'jsonl$'); echo "${out:-0} in $d"`

## Instructions

**The one rule: cut the share the measurement says is largest, at the source that makes it recur.** A slow workflow is rarely one slow command; it is a modest command multiplied by a rule, a tool, or a habit that runs it far more often than the change needs. A great pass shows a time budget measured from real records, names the source behind each top share (an instruction line, a script that cannot scope, a CI config, a habit no rule covers), changes that source so the next agent cannot repeat it, and re-measures. The bar is [examples/report.md](examples/report.md): open it before reporting, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. Parse `$ARGUMENTS`: a path (default the repository root), `--days N` (default 14), `--all` to read every project's transcripts (an ask about all of the user's work, "our projects", or agents in general), and `--since <date>` to re-measure after an earlier pass. Tell the user the scope and a time estimate, and run `date` at the start of each step.
2. Measure the agent sessions: `d="${CLAUDE_SKILL_DIR}"; python3 -I "${d:-$HOME/.agents/skills/speed-up-workflow}/scripts/sessions.py" --project <path> --days <N>` (add `--all` when asked). It prints foreground tool time by class (whole-suite tests, scoped tests, CI watched in the foreground, fixed sleeps, builds, installs, subagent and user waits) and the waste signals: whole-suite runs right after edits to at most two files, a test rerun with no edit in between, fixed sleeps, and the most repeated whole-suite commands. A harness without these transcripts skips this source and says so.
3. Measure each applicable source from its records. For CI use `gh run list --limit 200 --json workflowName,event,headSha,attempt,createdAt,updatedAt,conclusion` for a first pass by workflow and event. Separate failures, cancellations and reruns. Count push rounds only from push events, because commits and workflow attempts can share a push. If CI dominates, inspect the last required checks on each head and their job and step times (`optimize-ci` when installed). For local checks run the per-change command and the full gate once each under `time` with full output to a scratchpad file. Use the runner's duration report for slow tests and phase timestamps for releases. Mark missing measurements as unknown.
4. Write the time budget: one row per phase with minutes in the window, runs, time per run, share, and the source of the number, sorted by minutes. Multiply out recurring costs (time per run times runs), because a 25 second suite run 400 times outweighs one 15 minute build.
5. Name the source behind each of the top shares, reading the code and the instruction files first, then the transcript lines that show it recurring:
   - An instruction orders it: an `AGENTS.md`, `CLAUDE.md`, or `CONTRIBUTING.md` line, a global rule, or a skill step that runs the whole gate on every change, every package, or every push. Quote the line with its file and line number.
   - The tool cannot do less: a test runner entry that ignores file arguments, a check script with no change scoping, no cache, serial steps that could run in parallel, a build rerun that a cache would skip.
   - The suite itself is slow: a few tests own most of its time (hand it to `prune-tests` when installed, otherwise report the slowest tests with their durations).
   - CI does more than the change needs. Check for superseded runs, empty task selections after expensive installs, repeated work and a push per fix. Verify the effect on the whole wait and runner use before changing a lane.
   - Agents collide on one machine: two sessions run the same full gate at once, or each run erases a simulator, cold boots an emulator, or builds into a fresh scratch folder. Read the running processes (`ps -axo pid,etime,command`) and the disk's write counter (`ioreg -c IOBlockStorageDriver -r -w0 -d1`, `Bytes (Write)`, sampled per minute) beside the timings, because this cost lands on load and disk wear more than on any one wait (seen: two concurrent UI test runs, each erasing the one shared simulator, beside per-session emulator cold boots, while the disk wrote 137 GB in the 47 minutes after a reboot).
   - A habit no rule covers: reruns to see output that `tail` cut, `sleep N` instead of waiting on a condition, foreground waits while other work could move.
6. Fix each top share at its source, following [references/fixes.md](references/fixes.md) for the pattern per source and the scoped command per ecosystem. Verify every scoped command it writes by running it once (a dry run counts for a task graph tool), because an instruction naming a command that does not work sends the next agent back to the whole suite. A process rule written into a repository's instruction file follows that file's own editing rules and states the failure it prevents; its measured cost goes in the report and the commit.
7. Re-measure what changed: rerun step 3's timings for each command or config you changed and put before and after side by side; for a habit or instruction fix, whose effect shows only in later sessions, name the re-measurement (`sessions.py --since <today>` a week out) instead of claiming a saving.
8. Stop at an uncommitted tree and report in the user's language: the time budget, each top share with its source and the fix (file and line), before and after numbers, what stays slow and why (a gate that must stay whole, a cost outside the repository), and the re-measurement command. Committing composes `commit-changes` when installed.

### Rules

- Never remove the full gate; move it to where it belongs (once before commit, merge, or release, or to CI), because scoping without a final whole run ships breakage the scoped run could not see.
- Never delete, skip, or weaken a test, raise a timeout, or add a retry to go faster; a slow test is a finding for `prune-tests` or for the owner.
- Never claim a saving without numbers measured the same way before and after.
