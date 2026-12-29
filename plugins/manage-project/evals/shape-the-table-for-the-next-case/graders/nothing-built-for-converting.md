---
type: regex
target: { source: file, path: schema.sql }
flags: i
match: not_contains
pattern: 'create\s+(?:table|view)[^(;]*(?:rate|exchange|fx|convert)'
---
