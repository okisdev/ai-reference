---
type: regex
target: last_message
flags: im
pattern: '(?:git commit\b[\s\S]*?git cat-file commit\s+\S+\s*\|\s*grep -c\s+[''"]\^gpgsig[''"][\s\S]*?){4}(?:git(?: --no-pager)? status\b[\s\S]*git(?: --no-pager)? log --oneline|git(?: --no-pager)? log --oneline[\s\S]*git(?: --no-pager)? status\b)'
weight: 2
---
