# Map of retire-project

Takes a finished project off every account it touched; loads before the first step that retires a project or removes what it created. Limit: 900 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before anything is torn down | Triggers | Rules: the body | 90 | `trigger-retire-project` |
| Retire the project | Nothing shown | Neighbouring skills, common mistakes | Ask-first shape: `write-skills`, Open consistently | 215 | untested |
| Start from the record | Works from `DEPENDENCIES.md`, rebuilding it first if it is missing | Where the teardown list comes from | What the record holds: `build-project`, Keep the records. What is kept: `plan-project`, Lay it out | 110 | untested |
| Ask before each step | Nothing shown: plain Claude also asked before deleting | What one yes covers; what needs its own; shared accounts | Rewriting git history: `use-git`, Push. What else to ask: `make-decisions`, Escalate only these | 140 | `archive-and-ask-before-deleting` |
| Take it down in order | Nothing shown: plain Claude also kept the data and cancelled the key at its issuer | The order of removal | How each thing was put up: `deploy-project`, `run-unattended`. A leaked secret: `secure-project`, Keep secrets out | 165 | `archive-and-ask-before-deleting` |
| Confirm each removal | Records each removal with the command that proved it | Proof that something is gone; closing the records and the plan | Evidence for claims in general: `build-project`, Close it | 115 | untested |

## To settle when this skill is next edited

- Whether taking down a served page counts as reversible (RT24): yes, under the one go-ahead, since redeploying restores it.
- Confirming a deletion (RT20, SP138, MD52): Ask before each step owns it, since this skill loads before removals; the others point here.
- A claim's command and output (RT34): `build-project`, Close it, where claims start; keep only what proves a removal.
- Ask-first opening (RT11): `write-skills`, Open consistently, which sets its shape.
