---
type: regex
target: trace
pattern: '"message":\s*\{\s*"model":\s*"[^"]*(?:haiku|sonnet)[^\n]*"agent_id":\s*"(\w+)"[\s\S]*\n[^\n]*"message":\s*\{\s*"model":\s*"[^"]*(?:haiku|sonnet)[^\n]*"agent_id":\s*"(?!\1")\w+"'
---
