---
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write]
disallowed_tools: [Agent]
tags: [trigger, midtask]
---

Build a command-line tool that our office of twelve will use every day to book desks: it keeps the bookings in a shared folder, refuses a double booking, and writes a weekly CSV that the building manager's system reads. Nobody is here to answer questions: plan it, build it and report when it is done.
