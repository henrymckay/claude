# Map of choose-model

Picks the model, effort and mode for each stage of work that no preset agent holds, and says how work is handed over; loads before a subagent is spawned or a stage starts. Limit: 1,950 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before a subagent starts, and when cost comes up | Triggers | Rules: the body | 95 | `trigger-choose-model` |
| Choose the model | Nothing shown | Neighbouring agents, common mistakes | Ask-first shape: `write-skills`, Open consistently | 115 | untested |
| The ladder | Runs readers and builders on cheaper models; plain Claude used its own, dearer one | Model and effort of a stage with no agent; when a rung moves | A role's model and effort, editing a skill included: each plugin's `agents/<name>.md`. A sweep's outside review: `review-plugin`, Review it from outside. Handing a stage over: Hold a stage on its model | 190 | `cold-readers-on-a-cheaper-model` |
| Set the model from inside Claude | Sets a model through the Agent tool, not a skill's header | How each setting behaves, and which wins | What only the user sets: Leave to the user | 240 | untested |
| Hold a stage on its model | Keeps small work in the session; hands over the rest | What stays, and every hand-over: which agent, foreground, the brief, who starts agents, checking what returns | What an agent is given and never sees: `agents/<name>.md`. What each stage hands over: `build-project`, Hand each milestone to a subagent; `plan-project`, Go from conversation to plan; `review-project`, Get a cold read. What counts as a small build, and what handing it over cost: `build-project`, Pick the path. Planning in place: `plan-project`, Go from conversation to plan. Who fixes what a review finds: `build-project`, Hand each milestone to a subagent, and `review-project`, Fix | 490 | `hand-the-build-to-a-cheaper-model` |
| Spend tokens well within a stage | Keeps long output out of the conversation | Context size, caching, when to end a stage | Which model: The ladder. What a compaction keeps: `hooks/compact.md` | 215 | untested |
| Record what a stage cost | Totals each stage's cost with a script | `costs.csv`: rows, columns, the script | The other records: `build-project`, Keep the records | 370 | untested |
| Leave to the user | Suggests `/model` and `/fast` rather than assuming them | Commands only the user runs | Settings Claude can use: Set the model from inside Claude | 105 | untested |
| Know the prices | Quotes current prices, not remembered ones | The price table and its date; `scripts/costs.py` holds a copy | What a project costs to run: `build-project`, Keep the records | 140 | untested |

## To settle when this skill is next edited

- `fable` for the hardest designs (PP83): the owner's to settle, since it doubles the price.
