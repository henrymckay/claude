# Run a trial build

A trial build tests the plugins on a real project, so its planning is under test as much as its code.
It is a separate, paid event the owner starts, never part of a sweep.

- **The session under test plans and builds it; the coordinating session does neither**, even when "new project" fires `plan-project`: it writes a brief in the user's words that names no technology the skills should choose, starts a fresh session with only the plugins, and relays the user's own answers, never its own.
- **Run with nobody watching, it is a cloud session on the trial's repository alone**, as `build-project`'s `references/unattended.md` sets up, so it holds none of the owner's credentials or other projects, and none of their connectors once each is removed from the task and the template's deny is in place.
A local headless run sets `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`, the backstop `choose-model`'s Hold a stage on its model names, and says in its report what it ran with.
- **To show what the plugins are worth, do the same project twice**, with the plugins and with plain Claude and a paragraph of method, and have a reviewer who does not know which is which count missed requirements and mistakes.
- **Total its cost with `choose-model`'s script** from its transcripts, whether or not the build kept `costs.csv`, so every trial build is priced the same way.
- **Sweep what it leaves**, and a real build's wherever its run log can be read: its skill feedback, and a table from its transcript or run log of the skills the main session invoked against the skills the work called for (a language's skill for each language written, `write-tests` for each test, `build-project` for the build), with any stage served by the wrong model.
File each miss as feedback citing its file and line, since a session that skipped a skill never reports the gap itself, and every one-line trigger case passed while two builds missed skills mid-task.
- **Fill in the coverage map's evidence** where the marketplace's plan keeps one (`references/coverage-map.md`): each cell the build exercised gets the build as its evidence, and each it found wanting the issue it filed.
