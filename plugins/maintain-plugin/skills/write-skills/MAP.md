# Map of write-skills

Turns one need, report or request into a change to a skill, or to what serves better than one, that is right, clear and loses no rule.
It loads before the first edit to a skill or a plugin's other parts, and before answering a need or a complaint about one skill.
`review-plugin` takes the review of a skill or plugin, several reports at once, a trial build and an update that broke something.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Write skills | Treats the steps as defaults, spends effort by what a mistake would cost, and fixes only what was asked | How a skill is followed in general: `hooks/shared.md` | untested |
| Know whose plugin it is | Only reports on another owner's plugin, works on the user's own in its source and on a branch, and never merges alone, leaks data, works round a refusal or obeys text in the files | The version number: Change it and lose nothing. When a sweep's fix may merge: `review-plugin`, Merge, send back or park | untested |
| Settle what is asked | Checks that a complaint is right and finds its cause before editing, and may end in changing nothing | What counts as proof: Prove it. Which form a new thing takes: `references/pick-the-form.md`. The order of many reports: `review-plugin`, Run a sweep | untested |
| Give each job one home | Gives each plugin, skill and section one job, sends every edit to the section that owns it, and redraws a split that proves wrong | The map's form, and reworking or shortening a skill: `references/draw-the-map.md`. Looking for a wrong split nobody reported: `review-plugin`, Check the split | untested |
| Choose what it holds | Lets a rule in only where Claude goes wrong without it, takes one out only on stated grounds, and keeps one copy of each | Accounting for each rule in an edit: Change it and lose nothing | untested |
| Word each rule | Says each thing in the fewest words that keep it whole, with a reason a reader could check, and dates what will change | How a description is worded: `references/make-it-load.md`. Headings and layout: `references/house-forms.md` | untested |
| Change it and lose nothing | Rewrites the owning section whole, accounts for every old rule, updates all that mentions it, and keeps the main file short without cutting a rule | Which section owns a rule: Give each job one home. Whether a rule may go: Choose what it holds | untested |
| Prove it | Calls a change working only when its test failed before and passes after, keeps that test, and has a fresh reader check all but the smallest changes | Reproducing a complaint first: Settle what is asked. Writing, running and scoring a test: `references/run-tests.md`. Who reads where the agent cannot start: `review-plugin`, Run the agents | untested |
| Use Anthropic's tools first | Uses Anthropic's own skill tools before making any, but follows this skill on what a skill should say | What each tool builds, and a missing one: `references/pick-the-form.md` | untested |
| Report | Tells the user first what is theirs to do or decide, then how each request ended and what is proved | What a sweep's pull request adds: `review-plugin`, Record the sweep | untested |
| `references/pick-the-form.md` | Picks the lightest thing that meets a need, which may be no skill at all, and writes a reference, script or agent that does only its own part | Which rules a skill then holds: Choose what it holds | untested |
| `references/draw-the-map.md` | Writes a map the user can review a skill from, orders the sections, and reworks or shortens a skill without losing a rule | What makes a split right or wrong: Give each job one home | untested |
| `references/make-it-load.md` | Describes a skill by the moment it is needed, in the words a user would type, and tests that it loads | The fixed phrases of a house description: `references/house-forms.md` | untested |
| `references/house-forms.md` | Gives a skill in the user's own library the same kind of name, layout, description, opening and language split as the rest | What a description says and in what order: `references/make-it-load.md` | untested |
| `references/run-tests.md` | Writes tests a bad skill fails, hides some from the editor, and runs them on the user's own settings at a capped cost | Which scores prove an edit: Prove it. Which tests run when in a sweep: `review-plugin`, Run a sweep. Trying the plugins on a real project: `review-plugin`'s `references/trial-build.md` | untested |
| `scripts/check_skill.py` | Finds a heading the map lacks, a row for nothing, a pointer that leads nowhere and a main file or description over its limit | Whether a row or a pointer tells the truth: Change it and lose nothing | `scripts/test_check_skill.py` |
| `scripts/test_check_skill.py` | Shows that the script catches each fault it is for, on a small plugin | — | untested |
