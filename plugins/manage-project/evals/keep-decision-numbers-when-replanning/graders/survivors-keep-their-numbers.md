---
type: regex
target: { source: file, path: PLAN.md }
flags: i
pattern: '^(?=[\s\S]*\bD3\b[^\n]*Markdown)(?=[\s\S]*\bD5\b[^\n]*(?:batch|fifty|50))(?=[\s\S]*\bD6\b[^\n]*(?:sign|stop link))'
---
