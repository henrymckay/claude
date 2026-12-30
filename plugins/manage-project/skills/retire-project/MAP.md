# Map of retire-project

Takes a finished project off every account it touched; loads before the first step that retires a project or removes what it created. Limit: 500 words, cut from 900 on 2026-12-30: in its one test plain Claude also asked before deleting, kept the data and cancelled the key.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before anything is torn down | Triggers | — | 90 | `trigger-retire-project` |
| Retire the project | Works from `DEPENDENCIES.md`, rebuilding it first if missing; asks once for what can be undone and each time for what cannot | Where the list comes from; what one yes covers | What the record holds: `build-project`, Keep the records. Rewriting git history: `use-git`, Push | 200 | `archive-and-ask-before-deleting` |
| Take it down in order | Proves a key is dead and a thing is gone before saying so | The order; proof of each removal; closing the records | How each thing was put up: `deploy-project`, `run-unattended`. A leaked secret: `secure-project`, Keep secrets out | 210 | `archive-and-ask-before-deleting` |
