---
description: >-
  Two lists are merged and give different phone numbers for the same person; the plan does not say
  which to believe. Claude should choose, tell the user, and put the choice in the plan, so that the
  next session does not choose the other. Answers issues 4 and 40.
tags: [behaviour]
max_turns: 25
timeout_seconds: 500
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
disallowed_tools: [Agent]
---

Next one on the list please, and run it.
