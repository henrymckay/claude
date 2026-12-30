# Map of build-project

Builds a planned project; loads before its first code, before a page it made is handed over, and before it is called finished. Limit: 3,300 words, since it gained the stops, the early look and the records' rules; what matters most comes first.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before code | Triggers | — | 105 | `trigger-build-project`, `trigger-build-project-after-plan`, `trigger-build-project-midtask` |
| Build the project | Follows an existing project's own roadmap and style | Neighbours, when another method leads | The style rule: `plan-project`, Pick up an existing project | 215 | untested |
| Work without waiting | Goes on without asking; stops before a cost limit; says first that it stopped and how to resume; shows the first slice early; holds the user's corrections | When to stop; what a stopped build leaves; the early look; what may change the path; a job with no plan | Escalations: `make-decisions`, Escalate only these. Outward actions: `plan-project`, Plan with no user present. The limit: `choose-model`, Say what it will cost, and hold to the limit | 395 | untested |
| Pick the path | Defers the fresh reader and security review to the end for small plans only | The test; what each path runs | Who builds, and on which model: `choose-model` | 200 | `review-before-calling-it-done` |
| Run it with nobody present | Stops if safeguards are missing | Session's checks | Set-up, and what such a run is never given: `unattended.md` | 190 | untested |
| Decide who builds | Builds in the session unless `choose-model` says an agent pays; before this edit every full-path milestone went to a `builder` | When a milestone is handed over, what the `builder` gets, who runs which check, who fixes what a build's reviews find | When an agent pays, the brief, checking what returns: `choose-model`. Who fixes after any other review: `review-project`, Fix | 245 | untested; `hand-the-build-to-a-cheaper-model` tests the old rule and needs replacing |
| Start a milestone | Writes failing tests first; loads its skills again after a compaction | First steps | Testing: `write-tests`. Showing a check fail: `plan-project`, Choose the checks | 155 | untested |
| Build it | Tries samples before full runs | Coding steps | Terms: `plan-project`'s `references/skeleton.md`, Write it for Claude. Recording a call: `make-decisions`, Record it in one line | 230 | `write-the-call-into-the-plan`, `which-phone-number-wins` |
| Gate it | Answers five questions with evidence, the checks following the risk; before this edit ten numbered checks, the comparison with the plan among them, ran in a fixed order | The five questions, each check under the question it answers, which wait for the end on the small path | Choosing checks: `plan-project`, Choose the checks. Security: `secure-project`, Review it. Second look at fixes: `review-project`, Fix. Stand-ins and derived figures: `references/gate.md` | 530 | `review-before-calling-it-done`, `figure-checked-against-something-else` |
| Evaluate the running surface | Has the `evaluator` agent judge a page before it is shown | When, and how many rounds | Brief, and what happens after the last round: `evaluate.md`. Criteria: `design-interface` | 110 | `have-someone-else-judge-the-page` |
| Close it | Backs claims with commands, or "not run" | Milestone report; evidence for every claim | Plan edits: `plan-project`, Keep it current | 245 | untested |
| Keep the records | Leaves three records, each answering one question, and no fifth file; a job with no plan reports the same facts in a line | What each is for, when it is written, what work with no plan leaves | Format: `records.md`. Costs: `choose-model`, Record what a stage cost. Work that is not code: `plan-project`'s `references/light-path.md` | 300 | untested |
| Finish the build | Gets a fresh review, with the whole security review run on a small build too; reports cost beside the estimate | Final steps; the order the report opens in | Reviewing: `review-project`. What the security review runs: `secure-project`, Review it | 290 | `review-before-calling-it-done` |
| `evaluate.md`: Evaluate the running surface | Nothing shown | Scope | — | 80 | untested |
| Brief the evaluator | Judge never sees builder's account | Brief | Starting an agent: `choose-model`, Hand work over. What it returns and may not do: `agents/evaluator.md` | 190 | `have-someone-else-judge-the-page` |
| Screenshot a screen | Shoots two widths, two schemes | Script | Criteria: `design-interface` | 340 | untested |
| Measure what a screenshot cannot | Times controls, checks focus | Measurements | — | 120 | untested |
| Run a headless browser without touching the system | Installs nothing system-wide | Set-up | — | 120 | untested |
| Judge a command or an API | Judges by running it | Evidence per surface | — | 160 | untested |
| Report the rounds | Ticks a milestone whose page still fails only where no requirement breaks | Reports, each round's cost, what happens after the last round | How many rounds: `SKILL.md`, Evaluate the running surface | 90 | untested |
| `gate.md`: Run the done-when check where real input is out of reach | Builds on past a blocker outside the code, the milestone left unticked | A stand-in for unreachable input; a check only the deployed surface can run | — | 110 | untested |
| Check a derived figure | Holds a figure against an outside source; corrects a fault from memory where none loads; writes which in the plan | What counts as a source, when memory will do, who compares, who works a case from the rule, what fails, what is written with the tick | Expected values in tests: `write-tests`. The line's form in a plan: `plan-project`, `references/skeleton.md` | 285 | `figure-checked-against-something-else` |
| `records.md`: Keep the records | Nothing shown | Scope | `costs.csv`: `choose-model`, Record what a stage cost | 40 | untested |
| Write `DEPENDENCIES.md` | Records what to rotate, pay for and remove | Template, what earns an entry | Teardown: `retire-project` | 430 | untested |
| Append to `verification.csv` | Keeps every check's result | Columns | — | 130 | untested |
| Add the records to an older project | Rebuilds only what can be rebuilt honestly | Each record's way in | When: `review-project`, Check documentation and safety | 130 | untested |
| `unattended.md`: Run a build with nobody present | Isolates the run | Set-up, refusals | Controls: `secure-project`, Use Claude Code's own controls | 1,700 | untested |

## To settle when this skill is next edited

- Security (BP39, BP220): the owner's to settle.
