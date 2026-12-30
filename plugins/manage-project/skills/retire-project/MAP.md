# Map of retire-project

Takes a finished project off every account it touched; loads before the first step that retires a project or removes what it created. Limit: 900 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before anything is torn down | Triggers | — | 90 | `trigger-retire-project` |
| Retire the project | Follows an existing project's own runbook, the safety steps holding either way | Neighbouring skills, common mistakes | Style rule: `plan-project` | 230 | untested |
| Start from the record | Works from `DEPENDENCIES.md`, rebuilding it first if it is missing | Where the teardown list comes from | What the record holds: `build-project`, Keep the records. What is kept: the Teardown line in `plan-project`'s `references/skeleton.md` | 115 | untested |
| Ask before each step | Nothing shown: plain Claude also asked before deleting | What one yes covers; what needs its own; shared accounts | Rewriting git history: `use-git`, Push. What else to ask: `make-decisions`, Escalate only these | 145 | `archive-and-ask-before-deleting` |
| Take it down in order | Nothing shown: plain Claude also kept the data and cancelled the key at its issuer | The order of removal | How each thing was put up: `deploy-project`, `run-unattended`. A leaked secret: `secure-project`, Keep secrets out | 170 | `archive-and-ask-before-deleting` |
| Confirm each removal | Records each removal with the command that proved it | Proof that something is gone; closing the records and the plan | What a report shows for each claim: `build-project`, Close it | 115 | untested |
