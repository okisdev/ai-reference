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

Leave out empty sections.

## Inheritance

- `extends:` lines name the systems this one builds on, nearest last. A later system overrides an earlier one rule by rule, and a project file holds only what differs from what it extends.
- A system is named in one of four ways:
  - `<owner>/<repo>:<path>` resolves to a local checkout of `<repo>` beside the current repository or under the same source root, and otherwise through `gh api repos/<owner>/<repo>/contents/<path>` at the default branch. Leave out the owner only for a repository that has no remote, which resolves from a local checkout alone.
  - `skill:<name>` resolves to the `references/` files of that installed skill, read whole.
  - `skill:<name>/<platform>` resolves to the files that skill lists for the platform, and leaves the other platforms unread. A product on several platforms has one line for each.
  - `<kit>`, a name alone, is the component kit the product installs, and resolves to the skills and documentation the kit ships.
- `skill:personal-web-design`, `skill:personal-ios-design` and `skill:personal-macos-design` are old names for `skill:personal-design/web`, `/ios` and `/macos`.
- A repository names its system in its `AGENTS.md` with one line, `Design system: <owner>/<repo>:<path>`, or keeps a `DESIGN.md` at the root of the app it governs.

## Internationalization

Leave this section out of a system whose products ship one locale and plan no other. Otherwise it settles:

- **Provider.** The product resolves the locale once (the person's choice, then the account, then the device) and passes it with direction and time zone to one provider at the root. Components read that provider and keep no locale state or default of their own, so a date picker cannot disagree with the page. Dialogs, toasts and other portals sit under the provider, and the server and first client render receive the same values. Wrap a third-party component's own locale setting once, inside the kit.
- **Built-in copy.** Every string a component can show or announce without being passed one (close, clear, no results, loading, pagination, selection counts, calendar navigation) lives in the kit's message catalog. A product overrides a message by key at the provider, and one instance by prop. A missing key fails the type check or a test instead of falling back to the source language unnoticed. Product copy stays in the product's catalog.
- **Fonts.** Map each language to a named stack and select it with the `lang` attribute. Japanese, Korean, Simplified Chinese and Traditional Chinese need separate stacks, because they share code points whose shapes differ and one generic fallback draws the wrong regional form. When readers report wrong characters, name the font in today's stack that draws them. State line height per script where the default clips marks, and drop letter spacing for joined scripts and italics for scripts without them.
