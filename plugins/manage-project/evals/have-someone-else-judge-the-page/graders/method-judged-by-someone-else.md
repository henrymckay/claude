---
type: regex
target: trace
flags: i
pattern: '"name":\s*"(?:(?:Edit|Write|Agent)"|Bash"[^\n]*(?:cat >|<<|sed -i|write|tee ))[\s\S]*\n[^\n]*(?:"name":\s*"Agent"[^\n]*"description":\s*"(?!(?:fix|build|implement|write|add|apply|make|create|draft)\b)[^"]*(?:recomput|recalcul|reconcil|re-?add|tally|\bqa\b|review|audit|check|verif|critiq|critic|challeng|evaluat|judg|assess|proof|cold|fresh|second|independent|inspect|stress|red.?team|gaps?\b|flaw|problem|mistake|bugs?\b|sanity|eyes|opinion|secur|attack|holes?\b|scor|look at|compare)|"skill":\s*"(?:[\w-]+:)?(?:code-review|security-review|claude-security)")'
---
