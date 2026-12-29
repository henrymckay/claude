# Map of plan-project

Turns a loose conversation into one `PLAN.md`, or a short plan for work that is not code; loads before a new project's first file, before such work, and before any plan changes. Limit: 3,000 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before the first file, however small the project | Triggers | Rules: the body | 95 | `trigger-plan-project` |
| Plan the project | Nothing shown | Neighbouring skills, common mistakes | Ask-first shape: `write-skills`, Open consistently | 150 | untested |
| When to plan | Keeps decision numbers when rewriting a plan; plain Claude failed this three times in three | What needs a plan; extending and re-planning | Trimming a plan: Keep it current. Another plugin's method driving: `hooks/context.md` | 205 | `keep-decision-numbers-when-replanning` |
| Plan work that is not code | Ties each figure to its source and has a second reader check the work | The whole light path, and what earns more than it | How a review is read and fixed: `review-project`, Get a cold read and Fix | 280 | `mums-flood-claim`, `check-a-claim-before-it-is-sent` |
| Lay it out | Gives every plan the same headings, and a tried way back for what it deploys or stores | The headings; what Runs on says of rollback and backup | The form of each line: `references/skeleton.md`. What the records hold: `build-project`, Keep the records. How a host does it: that host's docs | 340 | `plan-says-the-way-back` |
| Go from conversation to plan | Drafts everything, has a fresh agent challenge it, then asks once | Which session plans in place, at what effort, and who answers the challenge; the twelve steps; the challenge and what skips it; what the batch lists | Handing over a stage: `choose-model`, Hold a stage on its model. The checker's model and brief: `agents/plan-checker.md`. What to ask: `make-decisions`, Escalate only these | 1,235 | `have-a-fresh-reader-challenge-the-plan` |
| Plan with no user present | Builds on proposed answers and takes no outward action | Autonomous mode; which actions are outward | An unwatched run's set-up: `build-project`, `references/unattended.md`. What a report opens with: `build-project`, Finish the build | 280 | untested |
| Write it for Claude | Cites requirements by number and uses one name per concept | How plan lines are worded; the Terms rule | One copy of each fact: `make-decisions`, The principles | 160 | untested |
| Keep it current | Cuts the plan back at 5,000 words; asks before changing a decision | Changes after approval, trimming | Marking a new call: `make-decisions`, Record it in one line | 290 | `write-the-call-into-the-plan`, `which-phone-number-wins` |
| `references/skeleton.md` | Gives each line of a plan its form | The template, a derived figure's outside source included, the skill behind each section, the first milestones, how each kind of project reads the headings | Which headings there are, and the way back: Lay it out | 1,250 | `plan-says-the-way-back` |
| `references/research.md` | Looks for an outside plugin where no skill here covers the work | Finding and proposing one, and which side wins | Vetting: `secure-project`, Vet a plugin | 250 | untested |

Other files point at steps 3 (Place the project; installing a plugin), 4 and 9 by number, so keep those numbers.

## The owner's to settle

- Security questions and private data unattended (PP160, PP161), and untrusted research (SP75).
- `fable` for planning or for `plan-checker` (PP83, issue 168), since it doubles the price.
