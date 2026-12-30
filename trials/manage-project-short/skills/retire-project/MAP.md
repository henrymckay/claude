# Map of retire-project

Takes a project, or one service, job or store of it, down for good without losing what is worth keeping.
It loads before the first step that retires one or removes what it created.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Retire the project | Aims for nothing lost and nothing left running, billing or able to sign in, by the project's own teardown notes where it has them | — | untested |
| Agree what goes and what stays | Works from the written record rather than memory, asks what to keep, takes one yes for what can be undone and one each for what cannot, and removes nothing when nobody is there | What the record holds: `plan-and-prove`, Write the plan. Everything else that needs a yes: `keep-safe`, A person confirms these, every time | untested |
| Take it down in order | Stops what runs first, opens and counts the archive before any store goes, shows each key is dead and each thing is gone, and closes the records before archiving the repository | A leaked secret: `keep-safe`, Keep secrets out. Mending a live job: `plan-and-prove`, Pick up an existing project | untested |
