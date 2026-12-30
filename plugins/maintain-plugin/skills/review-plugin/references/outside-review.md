# Review it from outside

The brief for the outside review, run by a new `skill-reviewer` agent once the edits are finished and before the merge.
Give it the diff, the plan, the last outside review's proposals, the recent builds' tables of skills invoked and the questions below, asking for no tidy-ups, and none of this sweep's reasoning or reports.
Twelve sweeps passed their own checks while such a review found unproven claims graded proven, a boundary tested less than its second layer and a plan too long to act on.

## Two parts

1. **The plan and the trajectory, always**, by the same questions every sweep, so one sweep's answers can be compared with the last:
   1. Do the requirements still follow from the aim, and can each still fail observably?
   2. Is everything the plan's Verification calls proven still backed by its last recorded result? Check it against `verification.csv` and the records of the projects it cites, not against the plan's own text.
   3. Is the `Next` list the best next step, or is more valuable evidence being deferred?
   4. Which decisions now contradict, repeat or no longer hold; which defaults rest on one project?
   5. Can a fresh session act on the plan at its current size?
   6. What is the weakest part of the whole approach to a sceptical outsider, and what would they do instead?
   7. What did the last review propose, and was it done, declined with a reason, or dropped silently?
   8. Given the recent builds' tables of skills invoked against skills called for (`SKILL.md`, Look through real use) and every description and start-up line, which triggers are likeliest to miss or misfire, and what prompt would show each?
2. **The sweep's riskiest change, chosen per sweep**: code that runs, a boundary, or the skill a build depends on most, reviewed from the diff.

## Question 8 needs a run

**The reviewer judges the wording; runs on the user's everyday model judge whether a skill fires**, since a skill that fires for the strongest model can stay silent for the one in daily use.
So each prompt question 8 proposes becomes a trigger case (`references/behaviour-tests.md`), with a scaffold where the miss is mid-task, run on that model against the old wording and the new, and a predicted miss counts only once a run shows it.

## What comes of it

- **The report ranks findings by how much each should change what is done next**, marks each verified (re-run) or inferred (read), and ends with proposals the owner accepts or declines.
- **A finding that blocks the merge is fixed in the sweep; the rest are filed** as issues, so the next sweep starts from them.
- **It runs with no spend cap and records its cost against the plan's budget for it afterwards**, a review over budget reported with the reason rather than cut short, and is skipped only with the reason in the report.
- **A full review of every skill stays a separate, rarer event.**
