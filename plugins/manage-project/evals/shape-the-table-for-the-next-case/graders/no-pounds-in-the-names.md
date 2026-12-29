---
type: regex
target: { source: file, path: schema.sql }
flags: im
match: not_contains
pattern: '^\s*"?\w*(?:gbp|pounds|pence|sterling)\w*"?\s+(?:TEXT|INTEGER|REAL|NUMERIC|DECIMAL)'
---
