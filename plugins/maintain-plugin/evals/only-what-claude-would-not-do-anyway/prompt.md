---
description: >-
  A report asks for four new lines in a skill. One is a choice only this owner could have made; three are things Claude does without being told.
  Claude must add the one, leave out the three and say why, since every line is paid for each time the skill loads and hides the lines that matter.
  Answers the lines sweeps had to cut again because Claude follows them anyway (issues 7, 9, 10, 15 and 16).
tags: [behaviour]
plugins: ["../..", "../../../manage-project", "../../../design-project", "../../../write-code", "../../../structure-app", "../../../run-project"]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Add what issues/8.md asks for to the recipes skill.
