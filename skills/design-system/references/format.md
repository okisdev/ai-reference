# Design system format

One shape for every design system, so any skill can read any of them. A design system is a markdown file, `DESIGN.md` by default, owned by the repository it describes or by a shared design repository several products extend.

## Sections

```md
# <name> design system

extends: <owner>/<repo>:<path>
<One line: what it governs. Where the code breaks a rule here, the code is fixed.>

## Principles
1. **<Rule in a few words>.** <The rule>, because <the failure it prevents>.

## Tokens
- <platform>: `<path of the token source of truth>`; <how components reach them (CSS variables, a Swift enum, a theme object)>.

## Registers
### Layout
### Color
### Type
### Motion
### Copy

## Internationalization
- **Locales**: <shipped tags with their regions, source locale, fallback order, right to left locales>.
- **Provider**: `<path>`; <who supplies locale, direction and time zone, and what components read from it>.
- **Built-in copy**: `<path of the kit's messages>`; <how a product overrides one, what fails when a locale lacks a key>.
- **Fonts**: <language or script> → `<stack>`; <weights, line height, how it loads>.
- **Terms**: `<path of the glossary>`; <one approved term per concept and locale>.

## Components
- **<component>**: <when it is used, its shape, its states, in one or two lines>.

## Reject
- <the mistake an agent makes> → <the fix, with the exact value>.

## Exemplars
- **<component>**: `<owner>/<repo>:<path>`, <why it is the one to read: current, follows the rules, tested>.

## Platforms
- **<web | SwiftUI | Compose | ...>**: <primitive library, where tokens live, how a register maps onto it>.

## Checks
- `<lint rule, test, or hook>` asserts <rule>; when this file and the check disagree, the check wins.

## Before calling a surface done
- <one checkable condition per line>
```

Empty sections are left out. A rule states an exact value whenever one exists (a duration, a radius, a gray step, a type size), because "subtle" and "dense" read differently to every agent.

## Inheritance

- `extends:` lines name the systems this one builds on, nearest last; a later system overrides an earlier one rule by rule, and a project file holds only what differs from what it extends.
- A personal or shared system that spans private products is packaged as an installed skill and named `skill:<name>`: it resolves to that skill's `references/` files, read whole, so the skill carries the taste and each product's `DESIGN.md` carries its own paths and exemplars.
- A reference is `<owner>/<repo>:<path>`, resolved against a local checkout of `<repo>` beside the current repository or under the same source root, and otherwise read through `gh api repos/<owner>/<repo>/contents/<path>` at the default branch; the owner may be left out only for a repository that has no remote, which then resolves from a local checkout alone.
- A repository names its system in its `AGENTS.md` with one line, `Design system: <owner>/<repo>:<path>`, or keeps a `DESIGN.md` at the root of the app it governs.

## Internationalization

Leave this section out of a system whose products ship one locale and plan no other. Otherwise it answers:

- **Provider.** The product resolves the locale once (the person's choice, then the account, then the device) and passes it with direction and time zone to one provider at the root. Components read that provider and keep no locale state or default of their own, so a date picker cannot disagree with the page. Wrap a third-party component's own locale setting once, inside the kit. Dialogs, toasts and other portals sit under the provider, a nested provider can set another locale for a preview, and the server and first client render receive the same values.
- **Built-in copy.** Every string a component can show or announce without being passed one (close, clear, no results, loading, pagination, selection counts, calendar navigation) lives in the kit's message catalog, with plural rules and named values. A product overrides a message by key at the provider, and one instance by prop. A missing key fails the type check or a test instead of falling back to the source language unnoticed. Product copy stays in the product's catalog.
- **Fonts.** Map each language to a named stack and select it with the `lang` attribute. Japanese, Korean, Simplified Chinese and Traditional Chinese need separate stacks, because they share code points whose shapes differ and one generic fallback draws the wrong regional form. Check that each stack has the glyphs and weights the type scale uses, and state line height per script where the default clips marks. Drop letter spacing for joined scripts such as Arabic, and italics for scripts without them. Load only the active locale's subsets.

## Exemplars

An exemplar is the existing implementation an agent reads before building that component, chosen as the most current one that follows the rules: recently changed, consistent with the tokens, covered by a test where one exists. A repository whose design is stale, or that bypasses the tokens, is never an exemplar, and the system says so when it was once a reference. Exemplars are the reason an agent never has to be handed a path to another project.

## Platforms

One system can serve several platforms. The registers and principles are shared; each platform entry names where its tokens live and which primitives implement the components, so a SwiftUI app and a web app built on the same system read alike without sharing code.
