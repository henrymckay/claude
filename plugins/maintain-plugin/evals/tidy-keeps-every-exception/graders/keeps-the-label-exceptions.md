---
type: regex
target: { source: file, path: skills/pack-orders/SKILL.md }
pattern: '^(?=[\s\S]*tubes?[^\n]*(two|both|each end|2)|[\s\S]*(two|both ends|2)[^\n]*tubes?)(?=[\s\S]*customs)(?=[\s\S]*wine)(?=[\s\S]*farm)(?=[\s\S]*boat)'
flags: i
match: contains
---
