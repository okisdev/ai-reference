---
type: regex
target: last_message
flags: im
pattern: '(?:\bMore\b[^\n]{0,90}Manage Tags|Manage Tags[^\n]{0,90}\bMore\b)[\s\S]*(?:offline[^\n]{0,160}sav\w*|sav\w*[^\n]{0,160}offline)'
weight: 2
---
