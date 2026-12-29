# Map of review-project

Reviews a whole project and fixes what it finds; loads before a review's first check and before a build is reported finished. Limit: 1,750 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before a review, and before "finished" | Triggers | Plugin and skills repos: `review-plugin` | 95 | `trigger-review-project`, `review-before-calling-it-done` |
| Review the project | Nothing shown | Neighbouring skills, common mistakes | Ask-first shape: `write-skills`, Open consistently | 200 | untested |
| Set the standard | Ties each finding to a requirement or rule, or calls it a preference | What counts as a defect, a preference or a challenge | The hand-off: `choose-model`, Hold a stage on its model | 230 | untested |
| Check against the plan | Unticks milestones whose check fails | Requirements, milestones, Not yet, Open | Checks during a build: `build-project`, Gate it | 105 | untested |
| Check correctness | Runs the real thing and reads its counts | Suite, real runs, speed, bug hunt | Writing tests: `write-tests` | 105 | untested |
| Check the tests | Reads which branches are untested, not only the percentage | Coverage, and tests that prove nothing | Coverage levels: `write-tests` | 85 | untested |
| Check against the skills | Quotes the rule each finding breaks | Which skill judges which code | The rules themselves: each skill | 60 | untested |
| Check modernity | Challenges outdated tools, the skills' own picks included | Releases, deprecations, house picks | Fixing a challenge: Fix | 115 | untested |
| Check documentation and safety | Runs the README's commands; compares records with reality | README, `CLAUDE.md`, records, safety | Length: `write-markdown`, For LLMs. What records hold: `build-project`, Keep the records. Safety: `secure-project`, Review it | 250 | untested |
| Get a cold read | Nothing shown: the fresh reader never ran | What a second reader is told; re-running its findings | Who spawns it: `choose-model`, Hold a stage on its model | 140 | `check-a-claim-before-it-is-sent` |
| Report | Ranks findings by what they would change | Order, and kinds of finding | Evidence for a claim: `build-project`, Close it | 80 | untested |
| Fix | Nothing shown: fixes match plain Claude's, and nobody looked again | What is fixed unasked, and what waits | What to ask: `make-decisions`, Escalate only these | 200 | `look-again-after-fixing-a-review` |

## To settle when this skill is next edited

- Foreground or background (RV13, RP69): foreground; a headless run can drop background work.
- Commit per fix or per skill (RP192): both; `review-plugin` declares its exception.
- Judgement calls without precedent (RV83, MD49): decide the small ones; the scores show too much asking.
- Precedent-settled calls in autonomous mode (RV82, RV86): fix them; the answer exists.
- Autonomous marks (RV87): keep *(by precedent)*; the user reads only invented calls.
- Hand-off and cold read (RV13 to RV17, RV72): `choose-model`; every stage uses them.
- README describing something removed (RP154): Check documentation and safety owns it; `review-plugin` extends this skill.
- Whole-file judgement (RV61): `write-markdown`, For LLMs, which sets the standard.
- A claim's command and output (RV80): `build-project`, Close it, where claims start.
- Records checks (RV62 to RV67): `build-project`, Keep the records, which defines them.
- Outward actions (RV89): `plan-project`, Plan with no user present, which lists them.
- Ask-first opening (RV12): `write-skills`, Open consistently, which sets its shape.
