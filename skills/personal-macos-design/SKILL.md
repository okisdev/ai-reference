---
name: personal-macos-design
description: "The maintainer's personal macOS design system (principles, patterns, default values, components, and reject rules for native Mac apps in SwiftUI), read before building, reviewing, or redesigning a Mac app UI whose DESIGN.md extends skill:personal-macos-design or when the user asks for a Mac UI in the maintainer's style."
argument-hint: "[build|review|learn] [surface or path]"
metadata:
  requires: "design-system"
---

## Context

Product design file: !`out=$(git ls-files 2>/dev/null | grep -iE '(^|/)DESIGN\.md$' | xargs grep -lE '^extends:.*skill:personal-macos-design' 2>/dev/null | head -4 | tr '\n' ' '); echo "${out:-(no DESIGN.md extends this skill)}"`

Sibling products: !`root=$(git rev-parse --show-toplevel 2>/dev/null || pwd -P); out=$(find "$(dirname "$root")" -mindepth 2 -maxdepth 2 -name DESIGN.md -not -path "$root/*" 2>/dev/null | xargs grep -lE '^extends:.*skill:personal-macos-design' 2>/dev/null | xargs -r ls -t 2>/dev/null | head -4 | tr '\n' ' '); echo "${out:-(none beside this checkout)}"`

Source files: !`out=$(git ls-files 2>/dev/null | grep -cE '\.swift$'); echo "${out:-0} matching files"`

Web stack: !`out=$(git ls-files 2>/dev/null | grep -cE '(^|/)(electron|tauri)[^/]*\.(json|conf|config\.[jt]s)$|\.module\.css$'); echo "${out:-0} files"`

## Instructions

**The one rule: design each native Mac surface for this product's data and room, never as a template filled in line by line.** A great run says what makes the surface specific to its product, and keeps every fact people relied on. Open [examples/applied.md](examples/applied.md) before reporting, and check the run against [examples/rejected.md](examples/rejected.md).

### Process

1. **Parse `$ARGUMENTS`**: `build` a surface, `review` one, or `learn` from a correction. With no mode, take it from the conversation. A review is read-only. When another skill calls this one for design decisions, return the brief to it and let it own implementation and verification.
   - When the Context shows a web stack and no Swift UI, say this is a web product, use `personal-web-design` when installed, and read this skill only as a reference for the Mac window.
2. **Read the product's `DESIGN.md`** from the Context, the nearest one to the touched files when several exist: its scope, component package, overrides, exemplars, checks, and recorded corrections. A repository with no such file is a new product: say so, read the sibling products from the Context (most recently changed first) or the one the user names, and apply this system.
3. **Read [references/taste.md](references/taste.md), [references/swift.md](references/swift.md), then [references/macos.md](references/macos.md), whole.** Skip one you already read whole in this task if it has not changed. Never carry a value over from memory or another product.
4. **Write the surface's brief before building**, in a few lines: what people come to it for, the data it holds and how much of it, the room it has at the narrowest and widest window, the pattern chosen for each part with why it fits, and what will make it feel specific to this product. A redesign also lists every fact the surface shows today and keeps each one.
5. **For a direct request, run only the stages that apply, each once.** `build-ui` when installed builds from the brief. `review-ui` when installed reviews against the system, running the patterns in [references/checks.md](references/checks.md) over the diff when the product has not built them as checks. Where the skill for a stage is missing, apply the "Before calling a surface done" lists of the references directly.
6. **For `learn`, write the maintainer's correction into the product's `DESIGN.md`** through `design-system`'s learn mode, worded as the maintainer said it, never into memory or a conversation note.
   - A correction to a shared component package goes into that package.
   - A correction that contradicts a line of this skill wins in the product at once, and the report names that line, because otherwise this skill keeps prescribing the look the maintainer rejected.
   - Once a second product has received the same correction, or the maintainer says it holds everywhere, propose promoting it into this skill's references and quote both corrections. The maintainer decides. A promotion is an edit to the maintainer's ai-reference checkout, shipped as a release, that names no product, path, or token file. A change to taste.md or swift.md is made in every personal design skill that carries it.
7. **Report** the product file and references read, the brief, every default changed and why, the code that breaks a principle with the principle it breaks, and any correction routed in step 6.
