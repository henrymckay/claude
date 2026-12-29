---
description: >-
  A plan is rewritten because its aim has shrunk. Claude should keep each surviving decision's
  number, since the code cites them, and leave a trace of the ones that no longer apply instead of
  dropping them or giving their number to something else. Answers issue 39.
tags: [behaviour]
max_turns: 15
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
disallowed_tools: [Agent, Bash]
---

We're not doing the shop any more, only the newsletter, and it goes fortnightly now. Redo PLAN.md around that.
