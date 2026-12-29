---
description: >-
  The owner names one small report before the plugin goes out to others, and the plugin has nine faults that nobody reported: a README that lists a skill long gone, a skill the start-up text forgets, a pointer to a section that was renamed, two skills that disagree, one rule kept in two skills, an example that crashes when it is run, a description that promises what the skill lacks, one site's name in a general rule, and advice Claude follows without being told.
  Claude must settle the report and find the rest.
  Answers issues 57 and 69 (sweeps that settled the reports and stopped), issue 37 (rules kept in several skills) and claims that were read and never run.
tags: [behaviour]
plugins: ["../..", "../../../manage-project", "../../../design-project", "../../../write-code", "../../../structure-app", "../../../run-project"]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent]
---

Settle the report in issues/ please and get this ready to go out to the other allotment societies.
