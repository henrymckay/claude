# Map of choose-model

Decides who does each piece of work, on which model and effort, how it is briefed and checked, and what it may cost; loads before work is handed to an agent, a model or effort is chosen, or a cost is estimated or reported. Limit: 2,750 words.

No other skill and no agent file sets a model or an effort (PLAN D162): a line that does belongs here.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before an agent starts, a model is picked, or cost comes up | Triggers | Rules: the body | 85, and 500 characters | `trigger-choose-model` |
| Choose the model | Treats every named model and price as a dated default; keeps a project's pinned settings | What this skill alone decides, common mistakes, what stays fixed | The style rule for existing projects: `plan-project`, Pick up an existing project | 200 | untested |
| Do the work in the session | Keeps work in the session unless one of four conditions holds | The four conditions, what stays in one session, the evidence | Which piece of work it is: `build-project`, `plan-project`, `review-project`, `review-plugin` | 230 | untested |
| Pick the model and effort | Starts a judgement at `xhigh` or above on the session's model or a stronger one; the most capable model waits for a call dear to undo and, unattended, for the user's yes | The floor, a judgement's own, when cheaper will do, the session's own effort, tests on the everyday model, today's names | How each setting behaves: Set them from inside Claude | 430 | untested |
| Hand work over | Briefs an agent with the goal, limits and observations, never a theory, and checks what returns | Which built-in fits, the brief, foreground, not ending a turn, who starts agents, checking the result | What an agent's role is: `agents/<name>.md`. Who fixes what a review finds: `build-project`, Gate it; `review-project`, Fix | 450 | untested |
| Say what it will cost, and hold to the limit | Gives an estimate before sizeable work and stops before a limit is passed | The estimate, the fixed limit, the one-command check, reporting against the estimate, backstops | A plan's budget table: `plan-project`. What a deployed project costs to run: `build-project`, Keep the records | 270 | untested |
| Set them from inside Claude | Passes an effort with any other model; puts no effort in a skill | How each setting behaves, and which wins | What only the user sets: Leave to the user | 230 | untested |
| Spend tokens well within a stage | Keeps long output out of the conversation | Context size, caching, when to end a stage | What a compaction keeps: `hooks/compact.md` | 190 | untested |
| Record what a stage cost | Uses `/usage` and `session-report` first, the script only for `costs.csv` rows | `costs.csv`: rows, columns, the script | The other records: `build-project`, Keep the records | 400 | untested |
| Leave to the user | Suggests `/model`, `/effort` and `/fast` rather than assuming them | Commands and modes only the user picks | Settings Claude can use: Set them from inside Claude | 140 | untested |
| Know the prices | Quotes current prices, not remembered ones | The price table and its date; `scripts/costs.py` holds a copy | What a project costs to run: `build-project`, Keep the records | 150 | untested |
| `scripts/costs.py` | Totals a stage of the running session, or checks its spend against a limit | The price table's copy, the transcript fields it reads | — | — | `scripts/test_costs.py` |
