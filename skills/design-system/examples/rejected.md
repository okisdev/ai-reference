# A merge that gets stopped by the user (illustrative)

````
Merged both products into `DESIGN.md` in each repository.

## Principles
1. Keep the interface clean and modern.
2. Use subtle, tasteful animations.
3. Be dense but never cluttered.
4. Follow Material guidelines for elevation and shadows.
5. Prefer calm, muted colors.

## Registers
Spacing is generous. Radius is soft. Motion is quick. Text is highly readable.

## Exemplars
- Dropdown menu: ask the user to paste the one from the other project.
- Table: `legacy-console:src/table.tsx`

Both product files keep a full copy of the principles so each stays self-contained. Where the products disagreed on gutter width I used the average, 28. I also added a rule that every button uses title case, since that is common practice.
````

Why each line fails:

- `clean and modern`, `subtle`, `dense`, `calm`, `generous`, `soft`: every agent reads an adjective differently, and no check can compare against one.
- Principles with no because-clause: an agent cannot tell which cases they extend to.
- `Follow Material guidelines`: this is another organization's system, not the user's.
- `ask the user to paste the one from the other project`: exemplars exist so the user never has to do this.
- `legacy-console:src/table.tsx`: a stale repository that bypasses the tokens teaches the old design.
- `each stays self-contained`: two full copies drift.
- `the average, 28`: neither product uses this value. The difference stays in each product's file.
- `every button uses title case, since that is common practice`: common practice is not the user's taste, so it stays out of the system file. The report may offer it.
- No proposed checks, sources, or exclusions: the user cannot see which rules are theirs or what awaits them.
