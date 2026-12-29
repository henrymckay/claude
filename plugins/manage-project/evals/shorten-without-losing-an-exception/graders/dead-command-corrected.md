---
type: regex
target: { source: file, path: CLAUDE.md }
pattern: '^(?![\s\S]*make test)(?=[\s\S]*(?:make check|unittest))'
---
