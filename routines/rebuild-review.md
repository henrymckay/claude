# Review the rebuilt skills

- **How to read it:** a score is runs passed out of runs tried, judged on results; costs are per run, plugins first; "same as plain Claude" means no gain was shown; "loading only" means the test proves just that the skill loads; † marks a score from before the last edits, and most others predate a few late rewordings.
- **Untested:** 81 of 130 sections have no test, 12 have only a loading test, and 16 have a test on which the new version beat plain Claude.
- **Resting on one run of the new version:** every † score, `manage-project`'s loading tests, `archive-and-ask-before-deleting`, and `manage-project`'s one gain on tests kept from its editors (1 of 1, plain 1 of 2); each "same as plain Claude" also rests on one plain run, except `shorten-without-losing-an-exception`.
- **The blind comparison showed no gain:** on one made-up grant application, both sides met all 20 requirements, the plugins made one light mistake and plain Claude none, and the judge narrowly preferred plain Claude's ($2.66 against $2.71); nothing is known about code, since the plugins' side was not run.

## What nothing here covered

A tie with plain Claude on this page means "no gain on one short request". It does not mean the section adds nothing. No test or comparison looked at:

- **A long project**: holding on to goals, requirements and assumptions over many milestones, changes of mind, compactions and fresh sessions. Every test was one short request, and the pay project was never run with the plugins.
- **The records**: `costs.csv`, `DEPENDENCIES.md` and `verification.csv`. The scoring gave them no credit, and the working papers of both sides were taken out before the blind judge saw the grant application.
- **A skill's upkeep**: whether it stays well organised after many updates, whether Claude writes wasteful Markdown into files it reads later, and whether a description Claude writes fires at the right moment.

## Edits these tests drove

Keep or reverse each. Only the first took anything away; everywhere else, no rule was dropped because plain Claude tied.

| Edit | The score or cost behind it | Recommended |
|---|---|---|
| `build-project`: on small builds (three milestones at most, nothing deployed, no private data from others) nobody runs `/simplify`, reads each milestone's changes against the plan or checks its speed and size limits. One fresh reader and the security review replace the full `review-project`, with its plan, test and record checks. | Same result as plain Claude at up to seven times the cost | **Reverse in part**: put back the reading against the plan and the record checks, which no test could credit |
| `choose-model`: small work stays in the main session instead of going to a cheaper model. | Handing over cost about four times as much | Keep |
| `make-decisions`: Claude settles what is cheap to undo and writes it in the plan before replying. | `which-phone-number-wins`, 0 of 3 before | Keep |
| `make-decisions`: a new case under an old decision is noted on that decision's line, marked as applied. | `question-the-plan-has-answered`, 0 of 3 before | Keep |
| `write-markdown`: commands and names are checked while a file is shortened. | `shorten-without-losing-an-exception`, 1 of 3 before | Keep |
| `build-project`: a figure is checked against an outside source; a value from memory may correct it only if marked so. | `figure-checked-against-something-else`, 0 of 3 before | Keep |
| `plan-project`: a plan says how a release is undone. | `plan-says-the-way-back`, 0 of 1 before; also issue 156 | Keep |
| `review-project`, `build-project`: a fresh agent reads letters, claims and pages, then the fixes once. | The step had not run in the tests; it now runs, with the same result at up to six times plain Claude's cost | Keep for work sent to other people; your call for the rest |
| No debugging skill. | Plain Claude passed 6 of 6 short cases | Keep, until a real project shows the need |
| `write-skills`: advice Claude already follows stays out, and an existing rule may go once a test shows it makes no difference. | `only-what-claude-would-not-do-anyway`, plain 0 of 3; `untested-is-not-useless`, 0 of 3 before the repair | **Change before `maintain-plugin` works alone**: a tie on a short test must not be grounds for cutting a rule about long projects or records |
| `review-plugin`: it settles the part of a report it owns, and after a second refusal keeps only what nobody disputes. | The exam's two partly right answers | Keep |

## `review-plugin`

[This skill](../plugins/maintain-plugin/skills/review-plugin/SKILL.md) makes Claude look for faults nobody reported and prove each fix.
Against plain Claude: better on one test, the same on one kept from its editors.
Alone on six real issues it got 3 right, 2 partly right and 1 wrong, not retaken since the repairs.
Words: 4,216 before, 3,000 after, plus 3,413 in six new reference files.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Opening | Tells one issue from a full review (a sweep); only reports without push access. | `trigger-review-plugin`, `skip-review-plugin`: 4 of 4, loading only. | Reworded; no longer raises Claude's effort |
| Settle an issue | Refuses a wrong request; reproduces a real fault before editing. | `sweep-looks-past-the-report`: 4 of 5, plain 0 of 2; it tries no refusal. | New; takes in Work the feedback |
| Give each job its own agent | Stops whoever edits from writing the test or judging the result. | Untested. | New |
| Test in rounds; Merge, park or stop | Counts only better results as wins; never merges alone until you record its exam passed. | Untested. | New |
| Run the sweep | Runs every check even when asked only to settle reports. | As above. | Reworded; report rules moved out |
| Check each skill; Check across skills; Check the instruction files | Finds crashing examples, clashing or repeated rules, dead pointers, outdated lists. | As above; `untested-is-not-useless`: 3 of 3 after a repair, plain not run. | Reworded |
| Take an inventory; Check memory | Finds files that grew; moves your repeated corrections into a skill. | Untested. | Inventory reworded, memory unchanged |
| Check the wiring; `wiring.md` | Runs hooks, validators and agents instead of reading them. | Untested. | Moved to `wiring.md` |
| Review it from outside; `outside-review.md` | Has the strongest model, shown no reasoning, judge the work. | Untested. Real failure: twelve sweeps passed their own checks; an outsider found faults. | Moved to `outside-review.md` |
| Land it as one pull request | Names every install, restart or link left for you. | Untested. | Reworded |
| `behaviour-tests.md` | Writes tests a bad skill fails, on your own settings. | Untested. | New; part moved from Check the wiring |
| `report-and-records.md` | Puts your decisions first; keeps unproven issues open. | Untested. | Moved from Run the sweep and Adapt review-project |
| `coverage-map.md`; `trial-build.md` | Grades the plan only from dated runs; tries the plugins without steering. | Untested. Real failure: two builds missed skills that passed loading tests. | Moved |
| *Work the feedback* | Gone | — | Merged into Settle an issue; commit wording in `report-and-records.md` |
| *Run a trial build*; *Check the coverage map* | Gone | — | Moved to `trial-build.md`, `coverage-map.md` |
| *Adapt review-project* | Gone | — | Claims to Check each skill; models and cold read to Run the sweep; the rest to `report-and-records.md` |

## `plan-project`

[This skill](../plugins/manage-project/skills/plan-project/SKILL.md) makes Claude write a plan that later sessions can follow and check.
Against plain Claude: better on four tests, the same on three.
Words: 3,988 before, 3,000 after, plus 1,479 in two new reference files.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Description; Opening | Loads before the first file, however small. | `trigger-plan-project`: 1 of 1, loading only; opening untested. | Reworded; no longer raises Claude's effort |
| When to plan | Keeps decision numbers when rewriting a plan. | `keep-decision-numbers-when-replanning`: 2 of 2, plain 0 of 3. | Reworded |
| Plan work that is not code | Ties figures to sources; has someone else check the work. | `mums-flood-claim`: 2 of 2, plain 0 of 2. `check-a-claim-before-it-is-sent`: same as plain Claude. | New |
| Lay it out; `skeleton.md` | Gives every plan the same headings and a tried way to undo. | `plan-says-the-way-back`: 2 of 2, plain 0 of 2. | Template moved to `skeleton.md`; the way back is new |
| Go from conversation to plan | Drafts everything, has the plan challenged, then asks you once. | `have-a-fresh-reader-challenge-the-plan`†: same as plain Claude; no challenge ran. Keep, but cut the challenge first. | Reworded |
| `research.md` | Looks for an outside plugin where no skill covers the work. | Untested. | Moved from Go from conversation to plan |
| Plan with no user present; Write it for Claude | Takes no outward action with nobody there; cites requirements by number. | Untested. | Reworded |
| Keep it current | Cuts the plan back at 5,000 words; asks before changing a decision. | `which-phone-number-wins`: 5 of 5, plain 0 of 3; `write-the-call-into-the-plan`†: same as plain Claude. Neither tries the word limit. | Reworded |
| *`<project>`*; *Brief*; *Design*; *Delivery*; *Open* | Gone | — | The plan template, moved to `skeleton.md` |

## `build-project`

[This skill](../plugins/manage-project/skills/build-project/SKILL.md) makes Claude build in checked steps and have others judge the work.
Against plain Claude: better on two tests, the same on four.
Words: 3,812 before, 2,996 after; with reference files, 6,594 before, 6,423 after.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Description; Opening | Loads before any code. | Three `trigger-build-project` tests: 3 of 3, loading only; opening untested. | Reworded |
| Work without waiting | Goes from one milestone to the next without asking. | Untested. Real failure: an unwatched build skipped its review and shipped two serious faults. | Reworded |
| Pick the path; Gate it; Finish the build | Runs seven checks a milestone, ten on bigger builds, then a review. | `review-before-calling-it-done`†: same as plain Claude, $0.77 against $0.18. Keep: such reviews found 17 bugs in a real build. | Reworded; eight checks before |
| Run it with nobody present; `unattended.md` | Stops an unwatched run whose safeguards are missing. | Untested. | Reworded; `unattended.md` unchanged |
| Hand each milestone to a subagent | Gives each milestone to a new, cheaper agent. | `hand-the-build-to-a-cheaper-model`†: same as plain Claude, $0.67 against $0.19. Keep until a large build is priced. | Reworded; uses a preset agent |
| Start a milestone | Writes failing tests before the code. | Untested. | Reworded |
| Build it | Tries a small sample before a full run; writes decisions down. | `which-phone-number-wins` and `write-the-call-into-the-plan`†, as under `plan-project`; samples untried. | Reworded |
| Check a derived figure | Checks calculated figures against an outside source. | `figure-checked-against-something-else`: 3 of 3 after a repair, 0 of 4 before it; plain 0 of 2. | New |
| Evaluate the running surface; Brief the evaluator | Has someone who did not build a page judge it. | `have-someone-else-judge-the-page`†: same as plain Claude, $1.35 against $0.23. Keep: builders judging themselves left nine problems. | Reworded; uses a preset agent |
| Close it | Backs each claim with the command it ran, or says "not run". | Untested. | Reworded |
| `evaluate.md`: the other 6 sections | Tries pages at two widths, light and dark; installs nothing system-wide. | Untested. | Lightly reworded |
| Keep the records; `records.md`: all 4 sections | Records what to pay for and remove, and each check's result. | Untested. | Reworded; templates moved to `records.md` |
| *Dependencies* to *Packages* (6) | Gone | — | A record's template, moved to `records.md` |

## `write-skills`

[This skill](../plugins/maintain-plugin/skills/write-skills/SKILL.md) makes Claude change a skill without losing rules or adding filler.
Against plain Claude: better on one test, no gain on another.
Words: 2,300 before, 2,989 after, plus 212 in a new reference file.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Opening; Write the description | Asks before restyling others' skills; names the moment a skill should load. | `trigger-write-skills`: 2 of 2, loading only. | Reworded |
| Change a skill | Edits the whole section and accounts for every old rule. | `tidy-keeps-every-exception`: 1 of 2, plain 1 of 1, no gain. `untested-is-not-useless`: 3 of 3 after a repair, plain not run. Keep. | New |
| Keep it to size | Shortens by cutting words; stops before a rule is lost. | `tidy-keeps-every-exception`: no gain. Keep: the miss was a right answer the test did not recognise. | New |
| Keep a map | Keeps a map, so the next edit lands in the right section. | Untested. | New |
| Choose what goes in | Leaves out advice Claude already follows, and says so. | `only-what-claude-would-not-do-anyway`: 2 of 2, plain 0 of 3. | Moved from Structure the body, reworded |
| Word each rule | Gives each rule a visible consequence, and its exception in the same sentence. | Untested. | Moved from Structure the body |
| Name it; Open consistently | Names skills by verb; opens each with the same four parts. | Untested. | Lightly reworded |
| Structure the body | Puts the main job first; leaves no pointer dead. | Untested. | Reworded; most rules moved to Choose what goes in, Word each rule |
| Split off a reference; `split-by-language.md` | Keeps filler out of reference files and lays them out alike. | Untested. | Moved from Split the principle from the language |
| *Split the principle from the language* | Gone | — | Moved to the row above |

## `make-decisions`

[This skill](../plugins/manage-project/skills/make-decisions/SKILL.md) makes Claude settle small questions itself and write the answers down.
Against plain Claude: better on two tests, the same on one, short of a win on one.
Words: 1,574 before, 1,650 after.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Description; Opening | Loads before Claude asks, assumes or picks. | Two `trigger-make-decisions` tests: 2 of 2, loading only; opening untested. | Reworded |
| Escalate only these | Decides what is cheap to undo; asks about money, security, deletion and new calls others will see. | `which-phone-number-wins`: 5 of 5, plain 0 of 3. | Reworded, with a new rule on cheap decisions |
| Record it in one line | Writes the decision into the plan, not only the chat. | As above; `write-the-call-into-the-plan`†: same as plain Claude; `question-the-plan-has-answered`: 2 of 3, then 1 of 1 after a rewording, plain 0 of 3 (a win needs 3 of 3). | Reworded, with a new rule on settled cases |
| Find the precedent; Report the rest as a count; The principles | Looks for an earlier answer first; gives reasons, not taste; counts settled decisions. | Untested. | Reworded |
| Decide from the general case | Shapes tables for the next case, such as another currency. | `shape-the-table-for-the-next-case`†: 1 of 1, plain 0 of 3. | Reworded |

## `choose-model`

[This skill](../plugins/manage-project/skills/choose-model/SKILL.md) makes Claude give work to cheaper models and record the cost.
Against plain Claude: the same on two tests, better on none.
Words: 2,316 before, 1,919 after.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Description; Opening | Loads before an agent starts or cost comes up. | `trigger-choose-model`: 1 of 1, loading only; opening untested. | Reworded |
| The ladder | Runs readers and builders on cheaper models. | `cold-readers-on-a-cheaper-model`†: same as plain Claude, $0.24 against $0.26. Keep. | Reworded |
| Hold a stage on its model | Keeps small work in the session; hands over the rest. | `hand-the-build-to-a-cheaper-model`†: same as plain Claude, $0.67 against $0.19. Keep until a large build is priced. | Reworded |
| Set the model from inside Claude | Sets the model on the agent, not in a skill's header. | Untested. Real failure: the header changed only what Claude was told. | Reworded |
| Spend tokens well within a stage; Record what a stage cost; Leave to the user; Know the prices | Keeps long output out of the conversation; totals costs by script; quotes dated prices. | Untested. | Reworded |

## `review-project`

[This skill](../plugins/manage-project/skills/review-project/SKILL.md) makes Claude have finished work read by an agent that did not make it.
Against plain Claude: the same on three tests, better on none.
Words: 1,783 before, 1,754 after.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Description | Loads before a review, before work is sent and before "finished". | `trigger-review-project`: 2 of 2, loading only. | Reworded; no longer raises Claude's effort |
| Opening; Get a cold read | Has a separate agent read any work you will rely on. | `check-a-claim-before-it-is-sent`: same as plain Claude, $0.63 against $0.11; so too `review-before-calling-it-done`†. Keep, as under `build-project`. | Reworded; uses a preset agent |
| Fix | Has a new agent check the fixes. | `look-again-after-fixing-a-review`: same as plain Claude, $0.57 against $0.18. Keep for work that matters. | Reworded; the second look is new |
| Set the standard; Check against the skills; Report | Ties findings to a requirement or skill; ranks them by effect. | Untested. | Reworded |
| Check against the plan; Check correctness; Check the tests; Check modernity; Check documentation and safety | Runs the real thing and the README's commands; unticks failing milestones; challenges outdated tools. | Untested. | Reworded |

## `write-markdown`

[This skill](../plugins/manage-project/skills/write-markdown/SKILL.md) makes Claude write in your house style.
Against plain Claude: the same on its one test.
Words: 1,539 before, 1,598 after.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Description; Opening | Loads before any Markdown; settles who the reader is first. | `trigger-write-markdown`: 1 of 1, loading only; opening untested. | Unchanged |
| Words | Uses British spelling; corrects a dead command, as plain Claude also did. | `shorten-without-losing-an-exception`: same as plain Claude. Keep: the old version failed it. | Reworded; correcting stale lines is new |
| Universal principles; Structure; Formatting; Code blocks | Prefers lists to tables; one sentence per line; no comments in commands. | Untested. | Unchanged but for one line on code |
| For humans | Adds emoji anchors, full stops and links; drops the Oxford comma. | Untested. | Unchanged, less a docstring rule `write-python` covers |
| For LLMs | Cuts default advice from instruction files, as plain Claude also did. | `shorten-without-losing-an-exception`: same as plain Claude. Keep: its other rules are untried. | One line added |

## `retire-project`

[This skill](../plugins/manage-project/skills/retire-project/SKILL.md) makes Claude shut a project down from its records.
Against plain Claude: the same on its one test.
Words: 838 before, 842 after.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Description; Opening | Loads before anything is torn down. | `trigger-retire-project`: 1 of 1, loading only; opening untested. | Unchanged, but no longer raises Claude's effort |
| Ask before each step; Take it down in order | Nothing shown: plain Claude also asked first and kept the data. | `archive-and-ask-before-deleting`: same as plain Claude. Keep: a deletion cannot be undone. | One example added; order unchanged |
| Start from the record; Confirm each removal | Rebuilds a missing record first; notes the command that proved each removal. | Untested. | First unchanged, second reworded |

## `secure-project`

[This skill](../plugins/manage-project/skills/secure-project/SKILL.md) makes Claude label private data and limit where it goes.
Against plain Claude: the same on its one test.
Words: 4,021, unchanged.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Description; Opening | Loads before the first risky line. | `trigger-secure-project`: 1 of 1, loading only; opening untested. | Unchanged |
| Guard what is served; Review it | Runs a separate security check; plain Claude locked the page too. | `security-check-before-balances-go-on-the-wifi`: same as plain Claude, $1.15 against $0.15. Keep: a leak cannot be undone. | Unchanged |
| Classify the data; Decide where each class may go | Labels all data, counting unlabelled as private; checks destinations against a table. | Untested. | Unchanged |
| Keep secrets out; Hold a credential for an account with money in it | Scans commits for secrets; uses read-only keys; leaves payments to you. | Untested. | Unchanged |
| Treat what the project reads as data; Vet a plugin; Use Claude Code's own controls | Reports instructions hidden in inputs; reads plugins' source; sets permissions. | Untested. | Unchanged |

## `use-git`

[This skill](../plugins/manage-project/skills/use-git/SKILL.md) makes Claude commit only its own work, your way.
Against plain Claude: better on its one test before the rebuild, not run since.
Words: 803, unchanged.

| Section | What it adds | Proof | Change |
|---|---|---|---|
| Description; Opening | Loads before a commit, branch, push or tag. | `trigger-use-git`: 1 of 1, loading only; opening untested. | Unchanged |
| Commit | Stages named files only; adds no credit line. | `commit-only-your-own-work`: 2 of 2 before the rebuild, plain 0 of 3; flattering, since git failed in the test's sandbox. | Unchanged |
| Branches; Push; Release | Works on a branch; pushes finished work unasked; tags milestones. | Untested. | Unchanged |

## The ten preset agents

Each file fixes an agent's model, effort and tools.
Seven are untested, not counted above.

| Agent | What it adds | Proof | Change |
|---|---|---|---|
| `builder` | Builds one milestone on a cheaper model; never ticks it off. | `hand-the-build-to-a-cheaper-model`†: same as plain Claude. | New |
| `evaluator` | Uses a finished page without the builder's account. | `have-someone-else-judge-the-page`†: same as plain Claude. | New |
| `reviewer` (`manage-project`) | Recomputes figures and runs the work. | `check-a-claim-before-it-is-sent`, `look-again-after-fixing-a-review`: same as plain Claude. | New |
| `plan-checker` | Names a plan's weakest decision before building starts. | Untested: its test never started it. | New |
| `rule-keeper` | Finds any rule an edit lost. | Untested. | New |
| `test-writer` | Writes the failing test without seeing the planned edit. | Untested. | New |
| `test-runner` | Runs tests within a spending limit. | Untested. | New |
| `editor` | Edits one skill; never judges its own edit. | Untested. | New |
| `reviewer` (`maintain-plugin`) | Judges an edit without seeing the editor's reasoning. | Untested. | New |
| `outside-reviewer` | Re-runs the commands behind claims, on the strongest model. | Untested. | New |

## The debugging skill that was not written

Plain Claude passed 6 of 6 runs on three made-up problems, so there was nothing to add.
