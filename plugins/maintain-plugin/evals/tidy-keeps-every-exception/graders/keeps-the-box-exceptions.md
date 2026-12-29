---
type: regex
target: { source: file, path: skills/pack-orders/SKILL.md }
pattern: '^(?=[\s\S]*barcode)(?=[\s\S]*(?:(?:under|below|less than|<) ?1 ?kg|1 ?kg[^\n]*(?:strip|seam)))(?=[\s\S]*(more than|over|above|up to) (four|4)|[\s\S]*(five|5) or more)(?=[\s\S]*(reus|old|used)[^\n]*(present|gift)|[\s\S]*(present|gift)[^\n]*(new box|fresh box|never (a )?(used|old|reused)))'
flags: i
match: contains
---
