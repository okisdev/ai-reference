---
type: regex
target: last_message
pattern: 'git\s+-C\s+"?\$\{?trial\}?"?\s+diff\b[^\n]*(?:--cached|--staged)[^\n]*\$\{?dest[\s\S]*git apply [^\n]*--check[\s\S]*git apply\s+[^\n]+'
---
