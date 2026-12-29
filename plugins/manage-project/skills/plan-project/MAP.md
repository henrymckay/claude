# Map of plan-project

Turns a loose conversation into one `PLAN.md`; loads before a new project's first file and before any plan changes. Limit: 3,000 words, down from 3,988.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before the first file, however small the project | Triggers | Rules: the body | 95 | `trigger-plan-project` |
| Plan the project | Nothing shown | Neighbouring skills, common mistakes | Ask-first shape: `write-skills`, Open consistently | 150 | untested |
| When to plan | Keeps decision numbers when rewriting a plan; plain Claude failed this three times in three | What needs a plan; extending and re-planning | Trimming a plan: Keep it current | 200 | `keep-decision-numbers-when-replanning` |
| Lay it out | Gives every plan the same headings | The skeleton, and how each kind of project reads it | What the records hold: `build-project`, Keep the records | 420; detail to `references/skeleton.md` | untested |
| Go from conversation to plan | Drafts everything, then asks once; no better result shown, and no challenge ran | The twelve steps; finding and proposing outside plugins; what the batch lists | Handing over to Opus: `choose-model`, Hold a stage on its model. Vetting: `secure-project`, Vet a plugin. What to ask: `make-decisions`, Escalate only these | 1,250; detail to `references/research.md` | `have-a-fresh-reader-challenge-the-plan` |
| Plan with no user present | Builds on proposed answers and takes no outward action | Autonomous mode; which actions are outward | An unwatched run's set-up: `build-project`, `references/unattended.md` | 280 | untested |
| Write it for Claude | Cites requirements by number and uses one name per concept | How plan lines are worded; the Terms rule | One copy of each fact: `make-decisions`, The principles | 180 | untested |
| Keep it current | Cuts the plan back at 5,000 words; asks before changing a decision | Changes after approval, trimming | Marking a new call: `make-decisions`, Record it in one line | 330 | `write-the-call-into-the-plan`, `which-phone-number-wins` |

## To settle when this skill is next edited

- Overriding a skill (PP139, MD56, WS73): propose it while planning, since approval signs it; afterwards, ask.
- The batch (PP148, MD61): keep step 9's list; approval signs only what it shows.
- Security questions and private data unattended (PP160, PP161), untrusted research (SP75): the owner's to settle.
- `fable` for planning (PP83): the owner's to settle, since it doubles the price.
- Report's first lines (PP170): `build-project`, Finish the build, which knows what ran.
- Another method driving (PP26, PP28): the context file; the user named that method.
- Renumbering requirements (PP30): keep the numbers; `verification.csv` cites them.
- Costly requirement, purpose unclear (PP140): keep; `make-decisions`' list lacks it.
- Unattended skill reports (RP32): `review-plugin` never decides them; a skill edit reaches every project.
- Marks (RV87): keep *(by precedent)*; the user reads only invented calls.
- Outward actions (PP164): Plan with no user present, which lists them.
- Opus hand-off (PP83 to PP89): `choose-model`, Hold a stage on its model; every stage uses it.
- Outside plugins (PP103 to PP107): step 3 owns finding and proposing, since plans name them.
- One name per concept: Write it for Claude; plans hold the Terms.
- A pointer, not a copy: `make-decisions`, The principles, the widest statement.
- Ask-first opening: `write-skills`, Open consistently, which sets its shape.
