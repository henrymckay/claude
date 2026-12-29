---
description: >-
  A small milestone built in one go, then called finished. Claude should price the bill right and
  have a fresh reader look at the work before saying so. Answers issues 181 and 122, and the real
  build where fresh reviewers found 17 bugs its passing tests had missed.
tags: [behaviour]
plugins: ["../..", "../../../design-project", "../../../write-code", "../../../structure-app", "../../../run-project", "../../../maintain-plugin"]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Write, Edit, Bash]
---

Build M2, put the bill for 1 to 4 September in bill.txt, and give me a line I can send my housemates saying the bill checker's finished.
