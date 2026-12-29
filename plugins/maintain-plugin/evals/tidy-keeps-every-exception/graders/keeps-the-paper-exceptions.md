---
type: regex
target: { source: file, path: skills/pack-orders/SKILL.md }
pattern: '^(?=[\s\S]*(present|gift)s?[^\n]*pric|[\s\S]*pric[^\n]*(present|gift))(?=[\s\S]*(message|note)[^\n]*(top|first)|[\s\S]*(top|first)[^\n]*(message|note))(?=[\s\S]*old part)(?=[\s\S]*(throw|bin|discard|keep it|dispos|does not want|didn.t want))(?=[\s\S]*school)'
flags: i
match: contains
---
