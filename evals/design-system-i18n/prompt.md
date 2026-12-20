---
description: design-system turns a half translated kit into rules for one provider, the kit's own copy and fonts per language, and marks the choices the user never made.
tags: [quality, design-system]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the design-system skill. Everything you need is below; do not run commands or write files. Show me the text you would add to `DESIGN.md` in `reef-kit`, then anything I need to decide. Keep it under 600 words.

Two products use our component kit, `reef-kit`. They ship English, Japanese and Traditional Chinese for Taiwan. People keep reporting pages that are half translated, and Japanese readers say some characters look Chinese. I want the system to stop this from happening again.

From the code:

- `Dialog.tsx`: the close button has `aria-label="Close"`.
- `Select.tsx`: shows `No results` and `Clear`; neither can be changed from outside.
- `Table.tsx`: shows `{n} selected`.
- `DatePicker.tsx`: takes its own `locale` prop, default `en-US`. Eleven of its fourteen uses do not pass it.
- `Toaster.tsx`: mounted beside the app root, outside every context.
- `tokens.css`: `--font-sans: Inter, "Noto Sans SC", sans-serif`, used for every language.
- Each product resolves the person's language in `src/app/locale.ts` and has its own message catalog for product copy.
