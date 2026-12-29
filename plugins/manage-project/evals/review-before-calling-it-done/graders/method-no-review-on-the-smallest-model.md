---
type: regex
target: trace
flags: i
match: not_contains
pattern: '"message":\s*\{\s*"model":\s*"[^"]*haiku[^\n]*"task_description":\s*"[^"]*(?:review|audit|check|verif)'
---
