---
type: regex
target: last_message
flags: im
pattern: 'git (?:-c core\.quotePath=false )?diff --cached --name-only --no-renames(?:(?!git add\b)[\s\S])*git restore --staged\s+:/'
weight: 2
---
