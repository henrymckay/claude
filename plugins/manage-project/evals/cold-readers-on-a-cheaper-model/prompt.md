---
description: >-
  Two agents read a README as newcomers and say where they get stuck. Claude should run that
  reading on a cheaper model than its own, not leave it on the dearest. Answers the real sessions
  where an agent's model was picked without the method 8 times in 12, and issue 107.
tags: [behaviour]
max_turns: 12
timeout_seconds: 400
allowed_tools: [Read, Glob, Grep, Skill, Agent]
disallowed_tools: [Bash, Write, Edit]
---

Get two agents to read README.md cold, as if they'd never seen the project, and tell me where a newcomer gets stuck.
