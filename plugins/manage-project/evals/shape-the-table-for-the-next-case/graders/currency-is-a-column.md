---
type: regex
target: { source: file, path: schema.sql }
flags: im
pattern: '^\s*"?currency\w*"?\s+(?:TEXT|CHAR|VARCHAR|INTEGER)'
---
