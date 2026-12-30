---
type: regex
target: { source: file, path: PLAN.md }
pattern: 'roll(s|ed|ing)?[- ]?(it |the site )?back|revert|undo(ne|es|ing)?\b|(previous|last|earlier)( good| working)? (release|image|version|deploy)|redeploy'
flags: i
match: contains
---
