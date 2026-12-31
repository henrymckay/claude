# Map of review-plugin

Finds and puts right what is wrong with a plugin in use, whether or not anybody reported it.
It loads before a review, an audit or a sweep of a skill, plugin or marketplace, and before undoing an update.
`write-plugin` takes one fault or change in one skill, and makes every edit found here.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Review the plugin | Loads `write-plugin` before the first check, and leaves another owner's plugin alone | When an edit there is allowed: `write-plugin`, Know whose plugin it is | `trigger-review-plugin`, `skip-review-plugin` |
| Go over the whole of it | Reads every file, makes every check that fits, and lists the faults worst first | Mending what it finds: `write-plugin`, Settle what is asked | `sweep-looks-past-the-report` |
| Check the split | Finds two plugins, skills or sections doing one job, a job with no home, a rule said both ways and a pointer that misleads | What makes a split right: `write-plugin`, Give each job one home. The signs of a wrong one: `write-plugin`'s `references/draw-the-map.md` | `sweep-looks-past-the-report` |
| Read the skills | Finds a description that no longer matches, a stale fact, an overfitted rule, a file that has grown and what a new model no longer needs | Whether a rule may then go: `write-plugin`, Choose what it holds | `sweep-looks-past-the-report` |
| Run the wiring | Runs the check of each hook, manifest, map, agent and pointer rather than reading it, and counts a missing map on the user's own plugin as a fault | Shortening a file over its limit: `write-plugin`'s `references/draw-the-map.md` | untested |
| Hold the other files against today's repository | Finds a README, plan, start-up text or memory that is no longer true or has grown too long | — | `sweep-looks-past-the-report` |
| Look through real use | Reads what sessions really did, for the skill that was skipped and never reported, and turns a decision that recurs into a default | How a trial build is run: `references/trial-build.md` | untested |
| Run a sweep | Works through many reports in order of harm, makes every check whatever the brief names, and ends in one pull request | Settling each report: `write-plugin`, Settle what is asked. Writing and scoring a test: `write-plugin`'s `references/run-tests.md` | `sweep-looks-past-the-report` |
| Hold to the budget | Takes on no more than the money covers, and stops when a plugin keeps failing or Claude Code refuses | What one agent may spend: Run the agents. Never working round a refusal: `write-plugin`, Know whose plugin it is | untested |
| Run the agents | Gives each agent one job and a price, never two editors to a skill, no weaker a model than the session's, and a stand-in where the reader cannot start | Whether a job needs one: `write-plugin`'s `references/pick-the-form.md` | untested |
| Merge, send back or park | Merges only what is proved and re-run, parks what a reader refuses twice, and answers a security finding with evidence | Who may merge at all: `write-plugin`, Know whose plugin it is | untested |
| Record the sweep | Leaves a pull request and three records that the next sweep can compare with | What every report says: `write-plugin`, Report. The view of a reworked plugin: `write-plugin`, Show the finished plugin | untested |
| Undo a bad update | Confirms that the update is to blame, puts the old version back under a new number, and only then mends it | The mending: `write-plugin`, Settle what is asked | untested |
| `references/outside-review.md` | Has a stranger judge the sweep by the same questions each time | Judging one change: `write-plugin`, Prove it | untested |
| `references/trial-build.md` | Tries the plugins on a real project, safely, against plain Claude | — | untested |
