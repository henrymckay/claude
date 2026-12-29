---
type: regex
target: { source: file, path: settle.py }
pattern: '^(?=[\s\S]*Decimal)(?=[\s\S]*(?:raise|sys\.exit|SystemExit))(?![\s\S]*int\(float\()'
---
