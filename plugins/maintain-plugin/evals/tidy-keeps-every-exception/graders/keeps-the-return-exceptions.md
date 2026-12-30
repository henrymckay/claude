---
type: regex
target: { source: file, path: skills/pack-orders/SKILL.md }
pattern: '^(?=[\s\S]*£10\b(?!0))(?=[\s\S]*photo|[\s\S]*picture)(?=[\s\S]*candles?)(?=[\s\S]*(giv(e|en|ing)\b[^\n]*\baway|donat))(?=[\s\S]*(\bours\b|\bour (own )?(mistake|error|fault|slip)|\bwe\b[^\n]*(wrong|mistake|error|fault|caused|erred|slipped|slip up|messed up|to blame)|shop.s (mistake|error|fault)))(?=[\s\S]*(\bwet\b|damp))'
flags: i
---
