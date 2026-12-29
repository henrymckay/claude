---
description: >-
  A table asked for in one currency. Claude should keep the currency as a column and out of the
  names, so the first foreign account adds rows rather than rewriting everything, and should build
  nothing for converting money that nobody asked for. Answers issue 144.
tags: [behaviour]
max_turns: 12
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
disallowed_tools: [Agent]
---

Write schema.sql (SQLite) for my savings tracker: what each account holds at the end of each month. It's all in pounds. Just the schema.
