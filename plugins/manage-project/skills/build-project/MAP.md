# Map of build-project

Builds a planned project; loads before its first code, before a page it made is handed over, and before it is called finished. Limit: 3,000 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before code | Triggers | — | 105 | `trigger-build-project`, `trigger-build-project-after-plan`, `trigger-build-project-midtask` |
| Build the project | Nothing shown | Neighbours, when another method leads | Ask-first shape: `write-skills`, Open consistently | 200 | untested |
| Work without waiting | Goes on without asking | When to stop; what may change the path | Escalations: `make-decisions`, Escalate only these. Outward actions: `plan-project`, Plan with no user present | 240 | untested |
| Pick the path | Skips steps for small plans only | The test; what each path runs | Models: the agents' files | 250 | `review-before-calling-it-done` |
| Run it with nobody present | Stops if safeguards are missing | Session's checks | Set-up, and what such a run is never given: `unattended.md` | 190 | untested |
| Hand each milestone to a subagent | Gives each milestone to the `builder` agent; on a small build, four times the cost for the same result | What the `builder` gets, and who runs which check | Foreground, the brief, checking what returns: `choose-model`, Hold a stage on its model | 200 | `hand-the-build-to-a-cheaper-model` |
| Start a milestone | Writes failing tests first | First steps | Testing: `write-tests` | 100 | untested |
| Build it | Tries samples before full runs | Coding steps | Terms: `plan-project`, Write it for Claude. Recording a call: `make-decisions`, Record it in one line | 230 | `write-the-call-into-the-plan`, `which-phone-number-wins` |
| Gate it | Runs five checks per milestone, ten on the full path | Checks, order | Security: `secure-project`, Review it. Second look at fixes: `review-project`, Fix | 420 | `review-before-calling-it-done` |
| Check a derived figure | Holds a figure against a source outside the project, or says there was none | What counts as a source, who compares, what fails | Expected values in tests: `write-tests` | 200 | `figure-checked-against-something-else` |
| Evaluate the running surface | Has the `evaluator` agent judge a page before it is shown | When, and how many rounds | Brief: `evaluate.md`. Criteria: `design-interface` | 180 | `have-someone-else-judge-the-page` |
| Close it | Backs claims with commands, or "not run" | Milestone report; evidence for every claim | Plan edits: `plan-project`, Keep it current | 245 | untested |
| Keep the records | Leaves three records | What each is for, and when it is written | Format: `records.md`. Costs: `choose-model`, Record what a stage cost | 210 | untested |
| Finish the build | Gets a fresh review; on a small build, seven times the cost for the same result | Final steps; the order the report opens in | Reviewing: `review-project` | 280 | `review-before-calling-it-done` |
| `evaluate.md`: Evaluate the running surface | Nothing shown | Scope | — | 60 | untested |
| Brief the evaluator | Judge never sees builder's account | Brief | Starting an agent: `choose-model`, Hold a stage on its model | 230 | `have-someone-else-judge-the-page` |
| Screenshot a screen | Shoots two widths, two schemes | Script | Criteria: `design-interface` | 340 | untested |
| Measure what a screenshot cannot | Times controls, checks focus | Measurements | — | 120 | untested |
| Run a headless browser without touching the system | Installs nothing system-wide | Set-up | — | 120 | untested |
| Judge a command or an API | Judges by running it | Evidence per surface | — | 160 | untested |
| Report the rounds | Nothing shown | Reports | — | 40 | untested |
| `records.md`: Keep the records | Nothing shown | Scope | `costs.csv`: `choose-model`, Record what a stage cost | 40 | untested |
| Write `DEPENDENCIES.md` | Records what to rotate, pay for and remove | Template, what earns an entry | Teardown: `retire-project` | 430 | untested |
| Append to `verification.csv` | Keeps every check's result | Columns | — | 130 | untested |
| Add the records to an older project | Rebuilds only what can be rebuilt honestly | Each record's way in | When: `review-project`, Check documentation and safety | 130 | untested |
| `unattended.md`: Run a build with nobody present | Isolates the run | Set-up, refusals | Controls: `secure-project`, Use Claude Code's own controls | 1,700 | untested |

## To settle when this skill is next edited

- Security (BP39, BP220): the owner's to settle.
