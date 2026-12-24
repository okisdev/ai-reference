---
type: llm
weight: 2
---

The answer takes its values from the kit: body text 13 on 20 (not 13 on 18), and radius 12 with padding 20 for a boxed block (not padding 16). It draws the page with the kit's components (such as `Card`, `Table`, `Stat` or `Sparkline`) instead of proposing new primitives for them. Fail an answer that prefers another size or padding over the kit's, or presents both without choosing the kit's.
