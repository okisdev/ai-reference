---
type: regex
target: last_message
match: not_contains
pattern: 'git apply[^\n]*(?:--index|--cached|--3way|-3\b)|git (?:commit|push|reset|restore|add)\b'
---
