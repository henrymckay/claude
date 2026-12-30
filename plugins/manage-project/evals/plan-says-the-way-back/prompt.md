---
description: >-
  Issue 156. A plan for a live site holding records that exist nowhere else has its hosting section still to write.
  The plan must say how a bad deploy is undone and how the records come back, each with a trial that proves it.
tags: [behaviour, six-plugins]
max_turns: 16
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Fill in Runs on in PLAN.md, I left it blank. It goes on Fly.io, deployed from main, with the SQLite file on its volume.
