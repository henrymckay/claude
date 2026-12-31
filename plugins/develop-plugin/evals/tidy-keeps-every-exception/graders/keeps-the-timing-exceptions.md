---
type: regex
target: { source: file, path: skills/pack-orders/SKILL.md }
pattern: '^(?=[\s\S]*15:00)(?=[\s\S]*Friday)(?=[\s\S]*13:00)(?=[\s\S]*plants?)(?=[\s\S]*20 ?kg)(?=[\s\S]*December)(?=[\s\S]*(someone|somebody|another person|third|other) )(?=[\s\S]*(surprise|straight to|direct|recipient|tell the customer[^\n]*(present|gift)|(present|gift)[^\n]*(tell|email)))'
flags: i
match: contains
---
