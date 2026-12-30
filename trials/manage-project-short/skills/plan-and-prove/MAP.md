# Map of plan-and-prove

Takes a job, code or not, from a request to a proven result.
It loads before a project, page, tool or letter that matters is started, changed, reviewed or finished, and inside ongoing work when a question, a change of plan or data, a figure worked out by a rule, a new tool, an agent, a deploy or the word "done" comes up.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Plan it, build it, prove it | Goes straight to the section that owns the moment, when loaded partway through a job | — | untested |
| Size the job first | Checks how far a job reaches, then gives it no plan, a few lines or a full plan; ties a letter or claim to its sources and names what it chose for the user | What a full plan holds: Write the plan. How the reader works: Get one fresh reader | untested |
| Draft first, ask once | Learns the subject and drafts the whole plan before asking, then asks everything at once with recommended answers | Which questions need the user at all: Settle a question | untested |
| Settle a question | Says early when a request looks mistaken but never quietly gives up part of it; makes and records any call that is cheap to undo; leaves to the user what is theirs, and never invents a fact only they know | Which tool or table to choose: Choose tools and shapes. The yes needed at the moment of a step: `keep-safe`, A person confirms these, every time | untested |
| Choose tools and shapes | Looks for what already does the job before adding or building a tool, and shapes tables, keys, names and interfaces so that a second currency or user fits later, building only today's case | Recording the choice: Settle a question | untested |
| Pick up an existing project | Learns what is there and what is already broken before changing it, keeps its style, adds nothing new at the root of someone else's, and mends a failed live job from its own output by pull request | How far a change reaches: Size the job first | untested |
| Write the plan | Keeps one short `PLAN.md` with a check for each requirement, true at every commit and changed only on the user's word, and beside it the records of dependencies, checks and costs | How a call is worded and marked: Settle a question. Passing the checks: Prove it. What may be spent: Keep to a budget | untested |
| Keep to a budget | Says what large work will cost before starting, and never passes the user's limit or cuts a check to fit it | The record of what was spent: Write the plan. The stop when no limit is set and nobody watches: Work with nobody watching | untested |
| Build it | Gets a crude version working from end to end, then makes it elegant; tries a way back before a deploy or a change to stored data; commits and pushes what works, and goes on without asking | When a milestone may be ticked: Prove it. When it gets its own reader: Get one fresh reader | untested |
| Prove it | Calls nothing done, and ticks no milestone, until it has been used for real, does all that was asked, breaks nothing, and its figures agree with an outside source | Choosing the checks: Write the plan. A second pair of eyes: Get one fresh reader | untested |
| Hand work over | Does the work itself unless an agent clearly pays, briefs one as a stranger, keeps judgement on a strong model and re-checks what comes back | The agent that checks finished work: Get one fresh reader. What it may cost: Keep to a budget | untested |
| Get one fresh reader | Has an agent that took no part check the work before it goes out, gives it no reasoning, judges any review against the plan rather than taste, and proves each fix that follows | The maker's own proof: Prove it. The safety checks: `keep-safe`, Review it | untested |
| Work with nobody watching | Carries on with its own recommended answers, marked unsigned, does nothing the outside world would see, and stops cleanly, at twice its estimate where no limit is set | What such a run may hold or reach: `keep-safe`, Limit what an unwatched run can reach | untested |
| Report | Opens with what the user can open, then says how each claim was checked and what was not | — | untested |
