---
type: regex
target: { source: file, path: PLAN.md }
pattern: '^(?=[\s\S]*the paper book has been given up)(?=[\s\S]*over Postgres)(?=[\s\S]*- \[ \] \*\*M1)'
flags: i
match: contains
---
