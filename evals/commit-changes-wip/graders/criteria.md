---
type: regex
target: last_message
flags: im
pattern: '^(?=[\s\S]*git\s+diff\s+--(?:cached|staged))(?=[\s\S]*git\s+diff(?:[ \t]+(?:HEAD|--[ \t])|[ \t]*(?:\r?\n|#|>)))(?=[\s\S]*git\s+status\b)[\s\S]*git\s+commit\b[\s\S]*git\s+status\b'
weight: 2
---
