# Map of build-project

Builds a planned project; loads before its first code and before it is called finished. Limit: 3,000 words (now 3,812).

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before code | Triggers | — | 95 | `trigger-build-project`, `trigger-build-project-after-plan`, `trigger-build-project-midtask` |
| Build the project | Nothing shown | Neighbours | Ask-first shape: `write-skills`, Open consistently | 170 | untested |
| Work without waiting | Goes on without asking | When to stop | Escalations: `make-decisions`, Escalate only these | 260 | untested |
| Pick the path | Skips steps for small plans only | Path tests | Models: `choose-model`, The ladder | 280 | `review-before-calling-it-done` |
| Run it with nobody present | Stops if safeguards are missing | Session's checks | Set-up: `unattended.md` | 170 | untested |
| Hand each milestone to a subagent | Builds on Sonnet; same result, four times the cost | Briefs | Hand-offs: `choose-model`, Hold a stage on its model | 210 | `hand-the-build-to-a-cheaper-model` |
| Start a milestone | Writes failing tests first | First steps | Testing: `write-tests` | 100 | untested |
| Build it | Tries samples before full runs | Coding steps | Names: `plan-project`, Write it for Claude | 220 | `write-the-call-into-the-plan`, `which-phone-number-wins` |
| Gate it | Runs eight checks per milestone | Checks, order | Security: `secure-project`, Review it | 400 | `review-before-calling-it-done` |
| Evaluate the running surface | Nothing shown: the judge never ran | Rounds | Brief: `evaluate.md` | 150 | `have-someone-else-judge-the-page` |
| Close it | Backs claims with commands, or "not run" | Report, evidence | Plan edits: `plan-project`, Keep it current | 230 | untested |
| Keep the records | Leaves three records | Records' format | Costs: `choose-model`, Record what a stage cost | 400; detail to `references/records.md` | untested |
| Finish the build | Gets a fresh review; same result, seven times the cost | Final steps | Reviewing: `review-project` | 250 | `review-before-calling-it-done` |
| `evaluate.md`: Evaluate the running surface | Nothing shown | Scope | — | 60 | untested |
| Brief the evaluator | Judge never sees builder's account | Brief | Spawning: `choose-model`, Hold a stage on its model | 230 | `have-someone-else-judge-the-page` |
| Screenshot a screen | Shoots two widths, two schemes | Script | Criteria: `design-interface` | 310 | untested |
| Measure what a screenshot cannot | Times controls, checks focus | Measurements | — | 120 | untested |
| Run a headless browser without touching the system | Installs nothing system-wide | Set-up | — | 120 | untested |
| Judge a command or an API | Judges by running it | Evidence per surface | — | 160 | untested |
| Report the rounds | Nothing shown | Reports | — | 40 | untested |
| `unattended.md`: Run a build with nobody present | Isolates the run | Set-up, refusals | Controls: `secure-project`, Use Claude Code's own controls | 1,700 | untested |

## To settle when this skill is next edited

- Report opening (BP29, BP150, PP170): steps not run, address, batch; honesty first.
- Overrides (PP139, MD56): ask only after approval, which signs earlier overrides.
- BP161: handing session spawns evaluators; cloud subagents cannot.
- BP182, CM62: script, own row; otherwise unrecorded.
- BP60, BP88: handing session runs steps 7, 8 and full-size after fixes, which can break them.
- BP108: one session row; the script cannot split it.
- Security (BP39, BP220): the owner's to settle.
- BP17: context file; the user named that method. Ask-first opening: `write-skills`.
- Clashes (BP78, MD57): settle small ones, so builds continue.
- PP30: keep requirement numbers; `verification.csv` cites them.
- Hand-offs, reviewers, `costs.csv`: `choose-model`; every stage needs them.
- Outward actions, Terms: `plan-project`; plans hold both.
- Evidence, records, refusals (BP48): Close it, Keep the records, `unattended.md`; builds make them.
