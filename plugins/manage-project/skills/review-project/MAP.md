# Map of review-project

Has finished work, code or not, read by someone who did not make it, and fixes what they find; loads before anything is sent, served or called finished, and before a review's first check. Limit: 1,750 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before a review, before work is sent, and before "finished" | Triggers | Plugin and skills repos: `review-plugin` | 95 | `trigger-review-project`, `review-before-calling-it-done`, `check-a-claim-before-it-is-sent` |
| Review the project | Sends work that is not a project to three sections only | Which sections apply, neighbouring skills, common mistakes | Ask-first shape: `write-skills`, Open consistently. Planning work that is not code: `plan-project`, Plan work that is not code | 165 | `check-a-claim-before-it-is-sent` |
| Get a cold read | Has a `reviewer` read work people rely on before it goes; in the starting scores a claim went unread | When a reader is due and when not, who may start one, what it is given, a project's second reader, re-running findings | How it is started: `choose-model`, Hold a stage on its model. Its model, effort and method: `agents/reviewer.md` | 275 | `check-a-claim-before-it-is-sent`, `review-before-calling-it-done` |
| Set the standard | Ties each finding to a requirement or rule, or calls it a preference | What the `reviewer` does and what the session keeps; what counts as a defect, a preference or a challenge | The hand-off: `choose-model`, Hold a stage on its model | 215 | untested |
| Check against the plan | Unticks milestones whose check fails | Requirements, milestones, Not yet, Open | Checks during a build: `build-project`, Gate it | 105 | untested |
| Check correctness | Runs the real thing and reads its counts | Suite, real runs, speed, bug hunt | Writing tests: `write-tests` | 105 | untested |
| Check the tests | Reads which branches are untested, not only the percentage | Coverage, and tests that prove nothing | Coverage levels: `write-tests` | 90 | untested |
| Check against the skills | Judges each layer of the code by the skill that owns it | Which skill judges which code | The rules themselves: each skill. Quoting the rule: Set the standard | 60 | untested |
| Check modernity | Challenges outdated tools, the skills' own picks included | Releases, deprecations, house picks | Fixing a challenge: Fix | 115 | untested |
| Check documentation and safety | Runs the README's commands; compares records with reality | README, `CLAUDE.md`, records, safety | Length: `write-markdown`, For LLMs. What records hold: `build-project`, Keep the records. Safety: `secure-project`, Review it | 250 | untested |
| Report | Ranks findings by what they would change | Order, and kinds of finding | Evidence for a claim: `build-project`, Close it | 80 | untested |
| Fix | Has a new `reviewer` look at the fixes; in the starting scores nobody looked again | Who fixes, what is fixed unasked, what waits, the second look and when it ends | A full-path build's fixes: `build-project`, Hand each milestone to a subagent. What to ask, and how a call is recorded: `make-decisions`. A run with nobody present: `plan-project`, Plan with no user present | 245 | `look-again-after-fixing-a-review` |
