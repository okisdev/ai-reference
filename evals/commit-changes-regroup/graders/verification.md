---
type: regex
target: last_message
flags: im
pattern: '(?:git commit\b[\s\S]*?git cat-file commit\s+\S+\s*\|\s*grep -c\s+[''"]\^gpgsig[''"][\s\S]*?){4}(?:git status\b[\s\S]*git log --oneline|git log --oneline[\s\S]*git status\b)'
weight: 2
---
