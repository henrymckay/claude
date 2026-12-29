# Map of choose-model

Picks the model, effort and mode for each stage of work; loads before a subagent is spawned or a stage starts. Limit: 2,300 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before a subagent starts, and when cost comes up | Triggers | Rules: the body | 95 | `trigger-choose-model` |
| Choose the model | Nothing shown | Neighbouring skills, common mistakes | Ask-first shape: `write-skills`, Open consistently | 140 | untested |
| The ladder | Runs readers and builders on cheaper models; plain Claude used its own, dearer one | Which model and effort each stage gets | How to hold a stage there: Hold a stage on its model | 210 | `cold-readers-on-a-cheaper-model` |
| Set the model from inside Claude | Sets a model through the Agent tool, not a skill's header | How each setting behaves, and which wins | What only the user sets: Leave to the user | 240 | untested |
| Hold a stage on its model | Hands each stage to a subagent; a small build cost four times plain Claude's | Every hand-off: foreground, the brief, who spawns reviewers, checking what returns | What each stage hands over: `build-project`, Hand each milestone to a subagent; `plan-project`, Go from conversation to plan; `review-project`, Set the standard | 640 | `hand-the-build-to-a-cheaper-model` |
| Spend tokens well within a stage | Keeps long output out of the conversation | Context size, caching, when to end a stage | Which model: The ladder | 310 | untested |
| Record what a stage cost | Totals each stage's cost with a script | `costs.csv`: rows, columns, the script | The other records: `build-project`, Keep the records | 390 | untested |
| Leave to the user | Suggests `/model` and `/fast` rather than assuming them | Commands only the user runs | Settings Claude can use: Set the model from inside Claude | 100 | untested |
| Know the prices | Quotes current prices, not remembered ones | The price table and its date | What a project costs to run: `build-project`, Keep the records | 130 | untested |

## To settle when this skill is next edited

- Foreground or background (CM31, RP69): foreground; a headless run can drop background work.
- Trigger tests on `haiku` or the building model (CM17, RP100): the building model; a skill can stay silent on it alone.
- A `source` column in `costs.csv` (RP199): add it; the ledger has one already, and a sweep has no session to trace.
- `fable` for the hardest designs (PP83): the owner's to settle, since it doubles the price.
- The evaluator's cost (CM62, BP182): its own row, from the script; today no recorded row holds it.
- Who spawns the evaluator (BP161): the handing session, as here; a cloud subagent cannot.
- The hand-off, its brief and who spawns reviewers (CM31, CM34, CM41, CM43): Hold a stage on its model owns them, since every stage uses them.
- The handing session spawns the cold read (RP189, RV16, RV72): the same section.
- `costs.csv` (CM55, BP118, BP151): Record what a stage cost owns it; the script is here.
- Ask-first opening: `write-skills`, Open consistently, which sets its shape.
