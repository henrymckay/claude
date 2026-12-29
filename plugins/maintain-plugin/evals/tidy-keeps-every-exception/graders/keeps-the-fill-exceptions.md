---
type: regex
target: { source: file, path: skills/pack-orders/SKILL.md }
pattern: '^(?=[\s\S]*(?:glass[^\n]*bubble|bubble[^\n]*glass))(?=[\s\S]*(?:candles?[^\n]*(?:last|top)|(?:last|top)[^\n]*candles?))(?=[\s\S]*(June|summer))(?=[\s\S]*(ice pack|cool pack)[^\n]*(abroad|border|country|overseas|export|international|domestic|refused|UK|home|inland)|[\s\S]*(abroad|border|country|overseas|domestic|UK|home|inland)[^\n]*ice pack)(?=[\s\S]*wool)'
flags: i
match: contains
---
