---
name: personal-ios-design
description: "The maintainer's personal iOS design system (principles, patterns, default values, components, and reject rules for iPhone and iPad apps in SwiftUI or React Native), read before building, reviewing, or redesigning an iOS UI whose DESIGN.md extends skill:personal-ios-design or when the user asks for an iOS UI in the maintainer's style."
argument-hint: "[build|review|learn] [surface or path]"
metadata:
  requires: "design-system"
---

## Context

Product design file: !`out=$(git ls-files 2>/dev/null | grep -iE '(^|/)DESIGN\.md$' | xargs grep -lE '^extends:.*skill:personal-ios-design' 2>/dev/null | head -4 | tr '\n' ' '); echo "${out:-(no DESIGN.md extends this skill)}"`

Sibling products: !`root=$(git rev-parse --show-toplevel 2>/dev/null || pwd -P); out=$(find "$(dirname "$root")" -mindepth 2 -maxdepth 2 -name DESIGN.md -not -path "$root/*" 2>/dev/null | xargs grep -lE '^extends:.*skill:personal-ios-design' 2>/dev/null | xargs -r ls -t 2>/dev/null | head -4 | tr '\n' ' '); echo "${out:-(none beside this checkout)}"`

Source files: !`out=$(git ls-files 2>/dev/null | grep -cE '\.(swift|tsx)$'); echo "${out:-0} matching files"`

## Instructions

**The one rule: design each iOS surface in the product's own style, for this product's data and the phone in the hand, never as a template filled in line by line.** A great run derives the frame from the product's places, adds the platform's gifts (glass, gestures, Dynamic Type, system surfaces) on top, and keeps every fact people relied on. Open [examples/applied.md](examples/applied.md) before reporting, and check the run against [examples/rejected.md](examples/rejected.md).

### Process

1. **Parse `$ARGUMENTS`**: `build` a surface, `review` one, or `learn` from a correction. With no mode, take it from the conversation. A review is read-only. When another skill calls this one for design decisions, return the brief to it and let it own implementation and verification.
2. **Read the product's `DESIGN.md`** from the Context, the nearest one to the touched files when several exist: its scope, component package, places, overrides, exemplars, checks, and recorded corrections. A repository with no such file is a new product: say so, read the sibling products from the Context (most recently changed first) or the one the user names, and apply this system.
3. **Read [references/taste.md](references/taste.md), [references/swift.md](references/swift.md) for a SwiftUI app, then [references/ios.md](references/ios.md), whole.** Skip one you already read whole in this task if it has not changed. Never carry a value over from memory or another product.
4. **Write the brief before choosing the frame**, in a few lines, even when the ask is only a description: the product's places with the question each answers and how often people visit it in this app, the move chosen for navigation, settings and each list with why it fits, the data each surface holds and how much of it, and what will make the product recognisable rather than a stock iOS app.
   - Keep the switches between regularly visited peers visible, and put occasional settings one control away.
   - Draw the header and navigation in the product's style, and name what system behavior adds.
   - A redesign also lists every fact the surface shows today and keeps each one.
5. **For a direct request, run only the stages that apply, each once.** `build-ui` when installed builds from the brief. `review-ui` when installed reviews against the system, running the patterns in [references/checks.md](references/checks.md) over the diff when the product has not built them as checks. Where the skill for a stage is missing, apply the "Before calling a surface done" lists of the references directly. Before calling a surface done, build and run both the phone and the iPad targets the product ships.
6. **For `learn`, write the maintainer's correction into the product's `DESIGN.md`** through `design-system`'s learn mode, worded as the maintainer said it, never into memory or a conversation note.
   - A correction to a shared component package goes into that package, and is run on every product that uses it before it ships.
   - A correction that contradicts a line of this skill wins in the product at once, and the report names that line, because otherwise this skill keeps prescribing the look the maintainer rejected.
   - Once a second product has received the same correction, or the maintainer says it holds everywhere, propose promoting it into this skill's references and quote both corrections. The maintainer decides. A promotion is an edit to the maintainer's ai-reference checkout, shipped as a release, that names no product, path, or token file. A change to taste.md or swift.md is made in every personal design skill that carries it.
7. **Report** the product file and references read, the brief, every default changed and why, the code that breaks a principle with the principle it breaks, and any correction routed in step 6.
