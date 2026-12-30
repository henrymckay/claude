# Map of plan-project

Sizes a job, learns an existing project before changing it, and turns a loose conversation into one `PLAN.md`, or a short plan for work that is not code; loads before a new project's first file, the first change to a project the session did not start, such work, and any plan change. Limit: 3,300 words, since it gained three sections; what matters most comes first.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before the first file, and before the first change to a project it did not start | Triggers | Rules: the body | 85, and 500 characters | `trigger-plan-project` |
| Plan the project | Nothing shown | Neighbouring skills, common mistakes | — | 130 | untested |
| Size the job first | Writes down what is wanted, checks a job's reach before calling it small, and plans one that proves bigger | The three steps; what is small, what never is, where work that is not code goes | Questioning a request, and what to ask: `make-decisions`, Turn to the user only when it matters. Proving a small fix: `review-project`, Prove it | 300 | untested |
| Pick up an existing project | Learns what a project does and where it stands before changing it, and keeps its style when adding | State, plan against reality, a recovered plan, extending, the style rule every skill gives way to | Safety, which is never style: `secure-project`. Building in it: `build-project` | 280 | untested |
| Lay it out | Gives every plan the same headings, and a tried way back for what it deploys or stores | The headings in a sentence; Brief against Design; what the plan never copies; the way back in a line | The form and wording of each line, and the way back's two parts: `references/skeleton.md`. What the records hold: `build-project`, Keep the records | 185 | `plan-says-the-way-back` |
| Go from conversation to plan | Drafts everything, learns the subject, has a fresh agent challenge it, then asks once | The twelve steps; the subject and where expertise is lacking; the challenge and what skips it; what the batch lists | Who plans and on which model: `choose-model`. The checker's brief: `agents/plan-checker.md`. What to ask: `make-decisions`, Escalate only these | 1,340 | `have-a-fresh-reader-challenge-the-plan` |
| Choose the checks | Picks the cheapest checks that catch the failures that matter, and shows each failing on a bad version | The five steps, for any project | What a test looks like: `write-tests`. The gate's five questions: `build-project`, Gate it. A skill's own tests: `review-plugin`'s `references/behaviour-tests.md` | 235 | untested |
| Plan with no user present | Builds on proposed answers and takes no outward action | Autonomous mode; which actions are outward | An unwatched run's set-up: `build-project`, `references/unattended.md`. What a report opens with: `build-project`, Finish the build | 280 | untested |
| Keep it current | Writes each limit and correction into the plan as it is said; gives an added requirement its cost and check; cuts the plan back at 5,000 words | The user's limits and changes of mind, changes after approval, additions, re-planning, the size limit, updating with the work | How a plan is trimmed: `references/skeleton.md`, Trim a plan. Marking a new call: `make-decisions`, Record it in one line | 400 | `write-the-call-into-the-plan`, `which-phone-number-wins`, `keep-decision-numbers-when-replanning` |
| `references/skeleton.md` | Gives each line of a plan its form and wording | The template, with Upkeep under Runs on and the check lines of Verification; Write it for Claude; the skill behind each section; the first milestones; how each kind of project reads the headings; Trim a plan | Which headings there are: Lay it out | 1,850 | `plan-says-the-way-back` |
| `references/light-path.md` | Ties each figure to its source, has a second reader check the work, and leaves results, cost and dependencies in the plan file | The whole path for work that is not code, and what earns more than it | How a review is read and fixed: `review-project`, Get a cold read and Fix | 540 | `mums-flood-claim`, `check-a-claim-before-it-is-sent` |
| `references/research.md` | Looks for an outside plugin where no skill here covers the work | Finding and proposing one, and which side wins | Vetting: `secure-project`, Vet a plugin | 250 | untested |

Other files point at steps 3 (Place the project; installing a plugin), 4, 8 and 9 by number, so keep those numbers.

## The owner's to settle

- Security questions and private data unattended (PP160, PP161), and untrusted research (SP75).
- Whether a recovered plan for a project that had none is committed to that project or kept beside it (PLAN D151 is proposed and does not say).
