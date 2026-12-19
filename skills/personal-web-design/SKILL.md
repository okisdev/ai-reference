---
name: personal-web-design
description: "The maintainer's personal web design system (principles, patterns, default values, components, and reject rules for browser apps and desktop apps on a web stack), read before building, reviewing, or redesigning a web UI whose DESIGN.md extends skill:personal-web-design or when the user asks for a web UI in the maintainer's style."
argument-hint: "[build|review|learn] [surface or path]"
metadata:
  requires: "design-system"
---

## Context

Product design file: !`out=$(git ls-files 2>/dev/null | grep -iE '(^|/)DESIGN\.md$' | xargs grep -lE '^extends:.*skill:personal-web-design' 2>/dev/null | head -4 | tr '\n' ' '); echo "${out:-(no DESIGN.md extends this skill)}"`

Sibling products: !`root=$(git rev-parse --show-toplevel 2>/dev/null || pwd -P); out=$(find "$(dirname "$root")" -mindepth 2 -maxdepth 2 -name DESIGN.md -not -path "$root/*" 2>/dev/null | xargs grep -lE '^extends:.*skill:personal-web-design' 2>/dev/null | xargs -r ls -t 2>/dev/null | head -4 | tr '\n' ' '); echo "${out:-(none beside this checkout)}"`

Source files: !`out=$(git ls-files 2>/dev/null | grep -cE '\.(tsx|jsx|css)$'); echo "${out:-0} matching files"`

## Instructions

**The one rule: the agent designs each surface for this product's data and room, standing on the maintainer's principles, with the patterns and default values as starting points the product's `DESIGN.md` or a better reading of the surface may change, never as a template filled in line by line.** A great run names the product file it read, says what makes the surface specific to its product, names the pattern it chose for each part and why it fits, keeps every fact people relied on, and reports where it departed from a default and why. Open [examples/applied.md](examples/applied.md) before reporting and check the run against [examples/rejected.md](examples/rejected.md).

### Process

1. Parse `$ARGUMENTS`: `build` a surface, `review` one, or `learn` from a correction; with no mode, take it from the conversation. Keep reviews read-only. When called for design decisions, return the brief to the caller and let it own implementation and verification.
2. Read the product's `DESIGN.md` from the Context (the nearest one to the touched files when several exist): its scope, its token source, its overrides, its exemplars, its checks, and the corrections recorded in it. A repository with no such file is a new product: say so, read the sibling products from the Context (most recently changed first) or the one the user names, and apply this system. For a design question, state which values are shared defaults and which are product overrides. Never invent a token source for a product without one. When authorized to change the design system, design rules kept in an `AGENTS.md` instead are moved into a new `DESIGN.md` that extends this skill, with a one line pointer left behind, because rules split across two files drift.
3. Read [references/taste.md](references/taste.md), then [references/web.md](references/web.md) whole. Principles hold unless the product file says otherwise; patterns are chosen per surface; defaults apply wherever the product file is silent and the surface reads well with them. Reuse the same complete sources already read in this task while their contents and product scope still match.
4. Before building, write the surface's brief in a few lines: what people come to it for, the data it holds and how much of it, the room it has on the narrowest and widest viewport, the pattern chosen for each part with why it fits, and what will make it feel specific to this product rather than generic. A redesign lists every fact the surface shows today and keeps each one, regrouped or visualized rather than dropped.
   For layout work, identify which elements belong together, which boundary separates independent tasks and who owns each inset. Check that the same relationships survive wrapping. Keep any already correct inner spacing when the failure is between groups. Give exact before and after distances for the affected edges.
5. For a direct request, run only the applicable stages once. `build-ui` when installed builds from the brief and owns the render check (`verify-ui` when installed). `review-ui` when installed reviews against the system, and [references/checks.md](references/checks.md) gives the patterns a review runs over the diff when the product has not built them as checks yet. Pass the brief and current evidence forward. For any missing stage, apply the "Before calling a surface done" lists directly.
6. `learn`: a correction from the maintainer goes into the product's `DESIGN.md` first, through `design-system`'s learn mode, worded as the maintainer said it. When a second product has received the same correction, or the maintainer says it holds everywhere, the report proposes promoting it into this skill's references with both corrections quoted, and the maintainer makes the call (an edit to the maintainer's ai-reference checkout, shipped as a release; a change to taste.md is made in every personal design skill that carries it). A correction that contradicts a line of this skill wins in the product at once, and the line is named in the report as a skill finding. Never write a correction into memory or a conversation note (seen: one product's answers were written into the skill for every product within minutes, and the maintainer called the result "a fixed dead method").
7. Report the product file and references read, the brief, the pattern behind each visible choice, every default changed and why, the code that breaks a principle with the principle it breaks, and any correction routed in step 6.

### Rules

- Never drop a fact people rely on to make a surface calmer; regroup, rank or visualize it.
- Never reproduce a reference product's layout or controls; take what it does well through `mirror-reference` when installed and re-express it in the product's components.
- Never carry a value over from memory or another product; a departure from this system is chosen for this surface, built, reported with its reason, and proposed for the product file, and a product's exemplars are read in place.
- Never write a product's own name, path, or token file into this skill; those belong in the product's `DESIGN.md`.
