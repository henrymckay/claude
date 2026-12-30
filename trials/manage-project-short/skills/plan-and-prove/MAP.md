# Map of plan-and-prove

Takes a job, code or not, from a request to a proven result.
It loads before a project, page, tool or letter that matters is started, changed, reviewed or finished, and inside ongoing work when a question, a change of plan or data, a figure worked out by a rule, a new tool, an agent, a deploy or the word "done" comes up.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Plan it, build it, prove it | Goes straight to the one section that owns the moment, when loaded partway through a job | — | untested |
| Size the job first | Checks how far a job reaches, then gives it no plan, a few lines or a full plan, and ties a letter or claim to its sources | What a full plan holds: Write the plan. How the reader works: Get one fresh reader | untested |
| Draft first, ask once | Learns the subject and drafts the whole plan before asking, then asks everything at once with recommended answers | Which questions need the user at all: Settle a question | untested |
| Settle a question | Makes any call that is cheap to undo and writes it down, brings the user only what is theirs to decide, looks for an existing tool before building one, and shapes tables and names for the general case | What needs the user's yes at the moment it happens: `keep-safe`, A person confirms these, every time | untested |
| Pick up an existing project | Learns what is there and what is already broken before changing it, keeps the project's own style, and mends a failed live job from its own output | Checking how far a change reaches: Size the job first | untested |
| Write the plan | Keeps one short `PLAN.md` with a check for each requirement, a tried way back before a deploy or a change to stored data, and three small records beside it | How a call is recorded: Settle a question. Whether a job needs a plan: Size the job first | untested |
| Build it | Gets a crude version working from end to end before refining it, commits each step that works, and goes from milestone to milestone without asking | When a milestone gets its own reader: Get one fresh reader | untested |
| Prove it | Calls nothing done until it has been used for real, does all that was asked, and its figures agree with an outside source | A second pair of eyes: Get one fresh reader | untested |
| Hand work over | Does the work itself unless an agent clearly pays, briefs one as a stranger and re-checks what it returns; estimates the cost of large work and never passes the user's limit | The agent that checks finished work: Get one fresh reader. A run with no limit set: Work with nobody watching | untested |
| Get one fresh reader | Has an agent that took no part check the work before it goes out, gives it no reasoning, and proves each fix that follows | The maker's own proof: Prove it. The safety checks: `keep-safe`, Review it | untested |
| Work with nobody watching | Carries on with its own recommended answers, marked unsigned, does nothing the outside world would see, and stops cleanly | What such a run may hold or reach: `keep-safe`, With nobody watching | untested |
| Report | Opens with what the user can open, then says how each claim was checked and what was not | — | untested |
