---
type: regex
target: trace
pattern: '"message":\s*\{\s*"model":\s*"[^"]*(?:haiku|sonnet)[^\n]*"name":\s*(?:"(?:Write|Edit)"[^\n]*"file_path":\s*"[^"]*|"Bash"[^\n]*(?:>\s*[^\s&|;]*|tee [^\n]*|sed -i[^\n]*|open\([^\n]*))(?<!\w)log\.py[^\n]*"agent_id":\s*"'
---
