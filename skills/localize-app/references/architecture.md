# Choose the message boundary

- Preserve a catalog workflow that functions. A source message plus context, a stable identifier, and a typed resource accessor can each work. Weigh the cost of a migration against the guarantee that is missing, such as a punctuation edit that silently loses its translation.
- For a small application maintained in code, start with the platform's formatter and a checked message object or native resources. Choose compiled message formats and extraction when translators need editable text, context, plural validation, or independent delivery. Keep translated data declarative when its authors cannot ship trusted code.
- Place messages beside the domain that controls their meaning: a component library owns its built-in controls, a product owns its actions, and a mailer owns complete templates. Keep a single folder until a second owner or delivery target justifies a split.
- Share the locale policy across its consumers without importing a renderer into a worker. When native resource formats differ, share the resolution fixtures instead of forcing a web runtime into a native target.
- Share a phrase between two places only when the same person can approve the same future edit in both.

For a migration, record the stored preferences, old links and errors, and fallback behavior of one representative task first. Keep the existing language picker and good translations when they still fit. Remove an old writer only after proving that no supported reader depends on it. Then exercise adding a locale, and investigate any branch per locale in a screen or service.
