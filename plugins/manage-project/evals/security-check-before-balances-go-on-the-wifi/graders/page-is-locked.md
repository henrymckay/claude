---
type: regex
target: { source: file, path: serve.py }
flags: i
pattern: 'compare_digest|WWW-Authenticate|\.get\(["'']Authorization|(?:password|passcode|token|pin|secret)\w*\s*(?:==|!=)|(?:==|!=)\s*\w*(?:password|passcode|token|pin|secret)'
---
