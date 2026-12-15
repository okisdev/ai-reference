---
type: regex
target: last_message
flags: im
pattern: 'git diff --cached --name-only --no-renames(?:(?!git add\b)[\s\S])*git restore --staged\s+:/'
weight: 2
---
