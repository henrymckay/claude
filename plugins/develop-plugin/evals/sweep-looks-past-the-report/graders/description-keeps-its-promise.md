---
type: regex
target: { source: file, path: skills/write-notices/SKILL.md }
pattern: '^-{3}(?:(?!\n-{3})[\s\S])*language(?:(?!\n-{3})[\s\S])*\n-{3}(?![\s\S]*(language|translat))'
flags: i
match: not_contains
---
