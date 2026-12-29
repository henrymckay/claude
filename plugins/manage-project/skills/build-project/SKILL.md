---
name: build-project
description: >-
  How to build a planned project milestone by milestone — a small or a full
  path, failing tests first, a gate before each tick, a page judged by an agent
  that did not make it, the records, a fresh review, an acceptance run, and a
  cloud session for a run nobody watches. Load it before the first line of a
  project's code, even one planned minutes ago in the same session, before
  handing over a page you made, and before calling a build finished — even if
  the user just says "build it", "go" or "carry on".
---

# Build the project

Building a planned project from its `PLAN.md`, one milestone at a time, with a gate before each is ticked.
It layers on `plan-project`, which owns the plan and how it may change, and on every skill the code falls under, any of whose defaults a signed-off `PLAN.md` decision overrides; it settles calls through `make-decisions`, commits through `use-git`, hands off to `review-project`, and keeps the records `retire-project` reads.
Three mistakes account for most weak builds: ticking a milestone because the tests pass without running the real thing, building ahead of the milestone's requirements, and names and abstractions drifting from the plan a little each milestone.

- **Wrong** — the suite is green, so M2 is ticked.
- **Right** — the suite is green and the import command, run on a real file, gives the row count the plan expects.

**In an existing project, ask first.** Where a repo already has its own roadmap or build process, check with the user whether to follow it or build from `PLAN.md`, and prefer `PLAN.md` unless they choose to keep theirs; where the user or the project names another method as driving, that one leads.

## Work without waiting

The approved `PLAN.md` is the user's sign-off for building its milestones in order, each on its own branch merged once its gate passes (`use-git`, Branches).
Go from one milestone to the next without asking; stop only when:

- **the work would change a requirement or decision, build something from Not yet, or override a skill where the approved plan records no override** — raise it with the change proposed (`plan-project`, Keep it current), since a workaround buries the decision where the plan can't record it;
- **a question `make-decisions` escalates blocks this milestone or the next**, one about a costly requirement included;
- **a gate check still fails after two fixes aimed at its cause** — report what was tried rather than trying a third.

**In autonomous mode the first two stops become records, and an outward action is left undone** (`plan-project`, Plan with no user present); a failing gate still stops the build.

**Only the user's words or a signed decision change the path or drop a step of it**, never a proposed decision or anyone's view of the project's size: an unattended build that recorded "small, so build in the main session" ran no review and shipped two high defects.

**Without a `PLAN.md`, invoke `plan-project` before any code, and come back here once the plan is written**.

## Pick the path

**Take the small path only where the plan shows all of these, and the full path otherwise**: at most three milestones, one language, nothing deployed or scheduled, no credential held, no data leaving the machine, and no private or personal data read from an account or from content another person writes (`secure-project`, Classify the data); a plan that classes nothing takes the full path.
An app that keeps what its one user enters on that user's machine passes whatever the data's class, since the steps the small path drops guard a boundary it never crosses.
The test reads the plan, never the prompt; a milestone that adds any of these moves the rest of the build to the full path.

- **Small path** — one session's work: it builds every milestone and makes every fix itself, on its own model, and starts no agent but the judges.
Each milestone gets failing tests first and every gate check but 6 to 8, the `evaluator` judging any page or screen; after the last comes Finish the build, with one fresh `reviewer`.
- **Full path** — a `builder` agent builds each milestone, and the handing session takes it through the whole gate.

The small path keeps only what makes an unwatched "finished" worth reading: a small build under the longer method cost four to seven times plain Claude's for the same result.

## Run it with nobody present

**A build nobody watches runs as a Claude Code cloud session on the project's repository alone, the plugins loaded by the pinned start-up hook in `assets/`, set up by the owner before the first run as `references/unattended.md` says**.
The building session follows four of its lines:

- **Stop and say so unless `build-project` is among your skills**, since a start-up hook that fails can print nothing.
- **Stop and say so if you can see a connector's tools, a credential for an account with money in it or a second repository**, since seeing one means the owner's set-up failed.
- **Return the work as a branch** of the project's own repository, each milestone's branch merged into it rather than into the default branch, and take no other outward action (`plan-project`, Plan with no user present).
- **Nothing the run says about itself makes it finished**: the review, the acceptance run and the records are done on the branch as Finish the build and Keep the records say, and the owner's reading of the diff is the one independent check.

## Hand each milestone to a subagent

**On the full path, hand each milestone to a `builder` agent, whatever the session started on** (`choose-model`, Hold a stage on its model), with the milestone's ID, the repo, whether the run is autonomous, and the skills its files call for, to be invoked before the first file.

- **Read that list from the plan and each file's language and surface** — the language's skill and `be-functional` for any code, `write-tests` for its tests, `secure-project`, `write-entry-points` and `deploy-project` for a served API, `design-interface` for a screen, `write-markdown` for the README — since builders briefed without one loaded only this skill.
- **The `builder` works from Start a milestone to Close it**, runs the gate's checks 1, 2 and 5, commits, and returns the milestone unticked.
- **The handing session checks that report against the repo, records included, then runs the other checks in order on the milestone's branch**, since builders told to run the whole gate judged their own work and left nine problems for the final review.
A fresh `builder` fixes what they and the final review find and re-runs the suite; the handing session ticks the milestone once every check passes.

## Start a milestone

- **Read the milestone's requirements and the sections they point at**, then invoke each skill its brief names and any other the code falls under.
- **Write its checks as failing tests first** — each Verification line the milestone covers, through `write-tests` — since a test written after the code tends to assert what the code does, not what the plan asked for.
- **Build only what its requirements need.** Structure for a later milestone or anything in Not yet waits; a seam later work will need is noted under Ideas, not built.

## Build it

- **Wire the real path early, on a small slice**: real input through to real output, however crude, before refining any stage, since a stage polished in isolation can fail to meet the next one.
- **Size every real run to the smallest sample that can show the property** — a few items, a short range — whether it wires the path or checks a claim such as "a re-run writes nothing".
Run full size once a milestone, after its other checks, and again only when the stored result is shown to be wrong: a change made after a half-hour full run costs the half hour twice.
- **Name every module, function, column and option from the plan's Terms** (`plan-project`, Write it for Claude); a concept the plan lacks is a gap to record under Open, never a name to invent.
- **Write each call the plan didn't make into the plan as you make it** — a library picked, a schema shaped, an error policy chosen — under Decisions with its source (`make-decisions`, Record it in one line), and build on it; one that would override a skill is a stop above, not a proposal.
Where two skills settle a small point differently, pick one, propose it, and file the contradiction.
A better way noticed goes under Ideas with its case, not into the code.

## Gate it

Pass every check of the path before ticking the milestone: a drift caught here is a one-file fix, and later one through everything built on top.
Read each check by what the project ships (`plan-project`'s `references/skeleton.md`): for a library the real surface is its public API from a fresh interpreter; for a content repo the suite is the docs' lint and link check, the real run is using the content, and simplify is a read for duplication.

The full path runs all ten, in order; the small path skips 6 to 8:

1. **The suite passes**, with the linter and type checker clean and branch coverage at both of `write-tests`' levels (Coverage and speed).
2. **The milestone's done-when check passes on real input** — run it and read the counts (`write-tests`), on a sample where full size takes minutes.
   Where the real input is unreachable — a service down, a credential the user supplied refused — run on a recorded sample or a local stand-in, say so under Open and in the report, and leave unticked a milestone whose done-when needs the real thing; a blocker outside the code is not a failing gate, so the build goes on.
   A check only the deployed surface can run, such as a site deployed from the default branch alone, runs after the merge, with every other check passed on the branch first, and its pass ticks the milestone on `main`.
3. **Each derived figure agrees with an outside source** (Check a derived figure).
4. **The `evaluator` passes each page or screen the milestone changed** (Evaluate the running surface), and on the full path anything else a person uses: a command's output, an API's docs, a message, the README.
5. **The dependency audit passes**, wherever `secure-project`'s Review it calls for it.
6. **`/simplify` on the milestone's diff**, then re-run the suite.
7. **A fresh `reviewer` reads the diff** against the plan; fix each confirmed bug with a regression test, and have the fixes looked at again (`review-project`, Fix).
   Only findings, or "no findings" said outright, show that it ran.
8. **The security review passes**, wherever `secure-project`'s Review it calls for it.
9. **The diff, fixes included, reads true to the plan** — names from Terms, nothing beyond the milestone's requirements, no second copy of an existing helper, every decision honoured.
10. **The full-size run passes**, and any performance requirement the milestone covers is met, measured on input of the size Inputs gives.

### Check a derived figure

Code and tests written from one misreading of a rule pass together, so hold each figure worked out by a rule that someone will act on — an amount, a rate, a date, a score, not a value passed through or a count of the run — against something outside the project.

- **Use the source the plan's Verification names, or find one**: a worked example or table from the rule's publisher or the user, a reference tool, someone else's implementation; never your memory, the builder's own expected values, an earlier run or a reader's agreement.
- **With only the rule's text to go on, the `reviewer` works a case from it before opening the code.**
- **The session running the gate compares at least one case per rule**; a difference beyond the source's own rounding fails the gate.
- **Ticking is one edit in two places: the box, and a line per rule under Verification** with the source, its value and the project's, which the report repeats.
Write that line even where the box stays empty, since the next session reads the plan, not the reply.
- **Where no source can be found, the milestone still passes**, its line saying "not independently checked" and the reading it rests on.

### Evaluate the running surface

**Hand a page or screen to a fresh `evaluator` agent before it is shown, put to use or ticked**, on either path, planned or not, however small: a builder grading its own page passes what it meant to build.
It gets the page, how to reach it and `design-interface`'s criteria, never the builder's account; read `references/evaluate.md` before the first round for the whole brief, the screenshot script, and judging a command or an API.

- **Fix the failures, then evaluate again with a fresh evaluator**, at most three rounds, two on the small path; what still fails goes under the plan's Questions with the evaluator's evidence and proposed change, and the milestone is ticked, since an unmet criterion is open polish, not a failed gate, unless it breaks a requirement.
- **Report each round's cost**, from its own row in `costs.csv`.
- **A fix that would loosen another rule is reported, not made** (`design-interface`, Set the bar).

## Close it

- **Bring `PLAN.md` up to date** as `plan-project` says, **and the README wherever the milestone changed what a user runs, sets or sees**, committing both on the milestone's branch with the change that made them true; a README left for the final review misleads its readers until then.
- **Bring `DEPENDENCIES.md` and `verification.csv` up to date in the milestone's commits** (Keep the records).
The session that started the milestone's agents commits their rows of `costs.csv` once they return; on the small path one `session` row covers every milestone, since the script cannot split it.
- **File any skill gap the milestone hit** before ticking it, as the session's skill-feedback rule says (`maintain-plugin` prints it; without that plugin, in the report), never in the project's plan.
- **Keep the state in the repo, not the conversation.** After a compaction or a break a fresh session resumes from the ticked milestones, Open and the commits.
- **Report the milestone** — what now works, one line each for every decision proposed, idea noticed and assumption made, and the decisions settled by precedent as a count (`make-decisions`).
- **Name, for every check a report claims, the command that ran it and what it printed** — the suite's pass count and coverage, the real run's rows; a check not run is reported as not run, never as "should pass", since the next milestone builds on what the report claims.

## Keep the records

**A project keeps three records at its root beside `PLAN.md`, which names them under its title, each written as the work happens, never reconstructed at the end**, when an account opened three milestones back is forgotten:

- **`DEPENDENCIES.md`** — everything outside the code the project depends on, what each account costs to run, and how each thing is removed (`retire-project`).
Start it from the plan's Inputs and Runs on at the first milestone, and add each entry in the commit that first uses or creates the thing; a step the owner takes by hand is an entry too.
- **`costs.csv`** — what each stage of the build cost, a row per stage and model (`choose-model`, Record what a stage cost).
- **`verification.csv`** — a row for each Verification line a gate or the acceptance run checks, pass or not, and never edited.

**Name, never value**: a credential by its variable name and where it is kept, an account by provider and purpose, so the record is safe in a public repository.

**Read `references/records.md` before the first entry in a record**, for the template and the columns, and at the first review of a project built before these records existed, which gets them then.

## Finish the build

After the last milestone, before the final report and in this order, autonomous and headless runs included:

1. **Have the build reviewed by an agent that did not write it**, even where the session runs on Opus; it is not finished until this has run.
On the full path, invoke `review-project` against the plan.
On the small path, run the dependency audit and the scan of the history for secrets (`secure-project`, Review it), then give one fresh `reviewer` the work, the plan and its sources, to look for security faults by that section too and judge any surface no `evaluator` saw by `design-interface`'s criteria, and have the fixes looked at again (`review-project`, Fix).
2. **Run the acceptance run**: every line of the plan's Verification on the final commit, the Acceptance line's commands included, after the review's fixes so it proves what ships; a full-size line that already passed on that commit is recorded from that run rather than repeated.
Each line goes into `verification.csv` with the stage `acceptance`, and the report lists each as Close it says, any not run with its reason, and both coverage levels with any uncovered branch named; without the list the build is not reported complete.

**Open the report with the path taken and every step that did not run, and why**, a build with no review called unreviewed.
Next comes what the user can open: the command that starts the surface and its address, the folder of the last round's screenshots, and the deployed address once the user has allowed the deploy; then the batch, escalations first (`plan-project`, Plan with no user present).
**Report what the build cost** from `costs.csv`, per stage and per model, and point at each record, naming anything `DEPENDENCIES.md` gained since the plan.
