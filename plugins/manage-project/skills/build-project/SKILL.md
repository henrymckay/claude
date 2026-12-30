---
name: build-project
description: >-
  How to build a planned project milestone by milestone — a small or full
  path, failing tests first, a gate of five questions before each tick, a page
  used on screen by an agent that did not make it, the records, a fresh review, an
  acceptance run, a run nobody watches. Load it before the first line of a
  project's code, even one planned minutes ago in this session, before
  handing over a page you made, and before calling a build finished — even if
  the user just says "build it", "go" or "carry on".
---

# Build the project

Building a planned project from its `PLAN.md`, one milestone at a time, with a gate before each is ticked.
It layers on `plan-project`, which sizes the job and owns the plan and how it may change, and on every skill the code falls under; it settles calls through `make-decisions`, leaves who does the work and on which model to `choose-model`, commits through `use-git`, hands off to `review-project`, and keeps the records `retire-project` reads.
Three mistakes account for most weak builds: ticking a milestone because the tests pass without running the real thing, building ahead of the milestone's requirements, and names and abstractions drifting from the plan a little each milestone.

- **Wrong** — the suite is green, so M2 is ticked.
- **Right** — the suite is green and the import command, run on a real file, gives the row count the plan expects.

**Without a `PLAN.md`, invoke `plan-project` before any code**: it sizes the job, and a sizeable one comes back here once the plan is written.
A small or middle job, in a project with a plan or without, takes none of this skill but Evaluate the running surface.

**A build is finished only once Finish the build has run**, on either path: a review by an agent that did not write it, then the acceptance run.

**In an existing project, learn it first and keep its style** (`plan-project`, Pick up an existing project): follow its own roadmap or build process where it has one, and build from `PLAN.md` where it has neither or the user asks for one.

## Work without waiting

The approved `PLAN.md` is the user's sign-off for building its milestones in order, each on its own branch merged once its gate passes (`use-git`, Branches).
Go from one milestone to the next without asking; stop only when:

- **the work would change a requirement or a signed decision, or build something from Not yet** — raise it with the change proposed (`plan-project`, Keep it current), since a workaround buries the decision where the plan can't record it;
- **a question `make-decisions` escalates blocks this milestone or the next**, one about a costly requirement included;
- **a gate check still fails after two fixes and a fresh look for its cause** — two failed fixes mean the cause is not yet found, so instead of a third give a new agent, on what `choose-model` gives a hard bug, the failure and what was tried, never a theory, and build meanwhile on what does not depend on it;
- **the next step would pass a cost limit the user set** (`choose-model`, Say what it will cost, and hold to the limit).

**In autonomous mode the first two stops become records, and an outward action is left undone** (`plan-project`, Plan with no user present); a failing gate or a cost limit still stops the build.

**A build that stops early says so in the first line of its reply**, and writes under the plan's Open what is done, what stopped it and the step that resumes it, so the next session carries on from the repo alone.

**On a build of several milestones, show something early and carry on**: once the first slice runs, tell the user what to open, without waiting for a reply, since a wrong turn seen at the first milestone costs one milestone.



## Decide what gets reviewed

**Every milestone passes its own checks before its tick (Gate it), and one thorough review, by agents that did not write the work, comes at the end (Finish the build).**
A milestone gets a fresh reader and a security review of its own, before its tick, only where a fault in it would do harm before the end comes:

- it moves money or holds a credential;
- it serves private or personal data or sends it off the machine, or reads content another person writes (`secure-project`, Classify the data) — an app that keeps what its one user enters on that user's machine does neither;
- it changes what cannot be put back, such as stored data or something already live.

Read this from the plan, never the prompt; where the plan classes nothing, class its data first.

**Four things are never skipped where they apply: the fresh reader, the security review, the acceptance run and, for a derived figure, the outside source or the line saying none was reached.**
Only the user's words or a signed decision drop one, never a proposed decision or a view of the project's size, since a build that sizes itself down skips the review that would find its defects.

## Know where the session runs

Settle this before the first milestone, since it decides what the build can reach and how the user sees it:

- **Claude Code on the user's machine** reaches their files, keychain, browser and signed-in tools, so `secure-project` matters most here; they open a page at its local address.
- **Claude Code in the cloud** (`$CLAUDE_CODE_REMOTE` is `true`) works on a fresh clone of the repository: no local file, keychain, memory or `~/.claude` of theirs, a limited network, and a machine that can be reclaimed when idle.
Push each step that works to the session's branch, and show a screenshot or, once they agree to the deploy, the live page, since they cannot open the machine's local address.
- **Chat or Cowork on claude.ai** has no checkout and none of these plugins unless saved to the account: plan there, and build in one of the other two.

### Run it with nobody present

**A build nobody watches runs as a Claude Code cloud session on the project's repository alone, the plugins loaded by the pinned start-up hook in `assets/`, set up by the owner before the first run as `references/unattended.md` says**.
**On the owner's own machine only under an agreement made before they leave**, for a build that needs what the cloud cannot reach, such as their private data or a job that runs there nightly.
In one message, name each piece of data and each read-only key it will read, the hosts it will call, the one schedule it will add and what could stall it (a permission prompt, a sleeping machine), and wait for the yes.
It covers those and nothing else: never a key to an account with money in it or one that can write, and no other outward action.
Record the key and the schedule in `DEPENDENCIES.md` with how each is removed; with no yes, build on made-up data and leave those steps for them.

The building session follows three of the set-up's lines:

- **Stop and say so if you can see a connector's tools, a credential for an account with money in it or a second repository**, since seeing one means the owner's set-up failed.
- **Return the work as a branch, the one outward action allowed** (`plan-project`, Plan with no user present), each milestone's branch merged into it rather than into the default branch.
- **Nothing the run says about itself makes it finished**: Finish the build and Keep the records are done on the branch, and the owner's reading of the diff is the one independent check.

## Decide who builds

**The session builds each milestone itself unless `choose-model` says an agent pays** (Do the work in the session); one that goes to an agent goes to a `builder`, side by side with others or on a cheaper model where that section allows it, briefed as the agent's description says.

- **Read the skills its files call for from the plan and each file's language and surface** — the language's skill and `be-functional` for any code, `write-tests` for its tests, `secure-project`, `write-entry-points` and `deploy-project` for a served API, `design-interface` for a screen, `write-markdown` for the README — since `builder` preloads only this one and may miss them.
- **The `builder` works from Start a milestone to Close it**, runs the suite, the done-when check and the dependency audit, commits, and returns the milestone unticked.
- **The handing session checks that report against the repo, records included, then runs the gate's other checks on the milestone's branch**, since a builder running the whole gate judges its own work.
The session or a fresh `builder` fixes what they and the final review find and re-runs the suite; the handing session ticks the milestone once every check passes.

## Start a milestone

- **Read the plan's Brief and Open, the milestone's requirements and the sections they point at**, then invoke each skill its brief names and any other the code falls under.
In a new session or after a compaction, invoke them and this skill again.
- **Write its checks as failing tests first** — each Verification line the milestone covers, through `write-tests` — since a test written after the code tends to assert what it does, not what was asked.
A check that is not a test is run once before the work, to see it fail (`plan-project`'s `references/write-the-plan.md`, Choose the checks).
- **Build only what its requirements need**, delight being one where the user asked for it. Structure for a later milestone or anything in Not yet waits; a seam later work will need is noted under Ideas, not built.

## Build it

- **Wire the real path early, on a small slice**: real input through to real output, however crude, before refining any stage, since a stage polished in isolation can fail to meet the next one.
- **Size every real run to the smallest sample that can show the property** — a few items, a short range — whether it wires the path or checks a claim such as "a re-run writes nothing".
Run full size once a milestone, after its other checks, and again only when the stored result is shown to be wrong: a change made after a half-hour full run costs the half hour twice.
- **Name every module, function, column and option from the plan's Terms** (`plan-project`'s `references/skeleton.md`, Write it for Claude); a concept the plan lacks is a gap to record under Open, never a name to invent.
- **Write each call the plan didn't make into the plan as you make it** — a library picked, a schema shaped, an error policy chosen — under Decisions with its source (`make-decisions`, Record it in one line).
Where two skills settle a small point differently, pick one, propose it, and file the contradiction.
A better way noticed goes under Ideas with its case, not into the code.
- **Once it works, make it elegant**: the first version that runs is the draft.
Reread it as the next person to change it, take out what it turned out not to need, say once what is said twice, and finish what the user opens first to the best the Interface names, before the gate.

## Gate it

Before ticking a milestone, answer five questions with evidence, since a drift caught later is fixed through everything built on top.
The checks under each are the usual way to answer it, and their number follows the risk: one check may answer two questions, one that cannot fail for this milestone is skipped and named as skipped, never one of the four under Decide what gets reviewed, and a risk the list misses earns its own, the cheap ones first (`plan-project`'s `references/write-the-plan.md`, Choose the checks).
Start the agents that judge the same commit side by side.
In a library or a content repo, read each check as `references/gate.md` says.

1. **Does it do the job?**
   - **The milestone's done-when check passes on real input** — run it and read the counts (`write-tests`).
   - **Each figure worked out by a rule and acted on agrees with a source outside the project** — an amount, a rate, a date, a score, not a value passed through or a count of the run — since code and tests written from one misreading pass together.
   - **Read `references/gate.md` once one of these arises**: real input that cannot be reached, which is no failing gate; a check only the deployed surface can run; a figure to check, for what counts as its source and the line its tick writes under Verification.
   - **The `evaluator` passes each page or screen the milestone finishes** (Evaluate the running surface); until a page is finished, open it and use it yourself.
   - **The full-size run passes**, last of all, and any performance requirement the milestone covers is met, measured on input of the size Inputs gives.
2. **Does everything that worked still work?**
   - **The suite passes**, earlier milestones' tests included, with the linter and type checker clean and branch coverage at both of `write-tests`' levels (Coverage and speed); in a project that was there before, each of its checks that passed before the change still passes.
3. **Is it what the plan asked for?** On every path, read by the session itself:
   - **The diff, fixes included, reads true to the plan** — names from Terms, nothing beyond the milestone's requirements, no second copy of an existing helper, every decision honoured, one style throughout, the project's own where it had one, and every limit and correction the user gave held, each written into the plan as they gave it (`plan-project`, Keep it current), since a long build loses an early one first.
4. **Does a fresh reader find no fault?** Only for a milestone Decide what gets reviewed names:
   - **A fresh `reviewer` reads the diff** against the plan; fix each confirmed bug with a regression test, and have the fixes looked at again (`review-project`, Fix).
     Only findings, or "no findings" said outright, show that it ran.
5. **Are data and money safe, where the milestone touches them?**
   - **The dependency audit passes**, wherever `secure-project`'s Review it calls for it.
   - **The security review passes** for a milestone Decide what gets reviewed names, its fixes looked at again too.

### Evaluate the running surface

**Hand a page or screen to a fresh `evaluator` agent before it is shown as finished or put to use**, planned or not: a builder grading its own page passes what it meant to build.
A change of a few words or one value on a page needs only your own look at it.
Before the first round read the first two sections of `references/evaluate.md`, the brief and the rounds; the rest is the evaluator's, which reads it itself.
**Fix the failures, then evaluate again with a fresh evaluator**, at most three rounds, two with no plan; a fix that would loosen another rule is reported, not made (`design-interface`, Set the bar).

## Close it

- **Bring `PLAN.md`, `DEPENDENCIES.md` and `verification.csv` up to date, and the README wherever the milestone changed what a user runs, sets or sees**, on the milestone's branch with the change that made them true, not at the final review (`plan-project`, Keep it current; Keep the records): a session after a compaction or a break resumes from the ticked milestones, Open and the commits, not the conversation.
The session that started a milestone's agents commits their rows of `costs.csv` once they return (`choose-model`, Record what a stage cost).
- **File any skill gap the milestone hit** before ticking it, as the session's skill-feedback rule says (`maintain-plugin` prints it; without that plugin, in the report), never in the project's plan.
- **Report the milestone** — what now works, one line each for every decision proposed, idea noticed and assumption made, and the decisions settled by precedent as a count (`make-decisions`).
- **Name, for every check a report claims, the command that ran it and what it printed** — the suite's pass count and coverage, the real run's rows; a check not run is reported as not run, never as "should pass".

## Keep the records

**A project keeps three records at its root beside `PLAN.md`, which names them under its title, each written as the work happens, never reconstructed at the end**:

- **`DEPENDENCIES.md`** — everything outside the code the project depends on, what each account costs to run, and how each thing is removed (`retire-project`).
Start it from the plan's Inputs and Runs on at the first milestone, and add each entry in the commit that first uses or creates the thing.
- **`costs.csv`** — what each stage of the build cost, a row per stage and model (`choose-model`, Record what a stage cost).
- **`verification.csv`** — what each check of a Verification line showed, pass or not.

**Name, never value**: a credential by its variable name and where it is kept, an account by provider and purpose, so the record is safe in a public repository.

**Each file answers one question, and no fact sits in two**: a summary across them is worked out when asked for, never stored in a fifth file.

**In a project that is not the user's own, commit them only if asked** (`plan-project`, Pick up an existing project).

**Read `references/records.md` before the first entry in a record**, for the template and the columns, and at the first review of a project built before these records existed, which gets them then.

## Finish the build

After the last milestone, before the final report and in this order, autonomous and headless runs included:

1. **Have the build reviewed by agents that did not write it**, however strong the session's model, after `/simplify` on a build large enough to hide a repeat, so that they read the code that ships.
Side by side, give a fresh `reviewer` the work, the plan and its sources, to judge too any surface no `evaluator` saw by `design-interface`'s criteria, and run `secure-project`'s Review it whole (in a project that already existed, on what the work changed and what that reaches); then have the fixes of both looked at again (`review-project`, Fix).
Invoke `review-project` for the rest of its checks where the build is deployed, scheduled, holds a credential or is more than one reader can take in.
2. **Run the acceptance run**: every line of the plan's Verification on the final commit, the Acceptance line's commands included, after the review's fixes so it proves what ships; a full-size line that already passed on that commit is recorded from that run.
Each line goes into `verification.csv` with the stage `acceptance`, and the report lists each as Close it says, any not run with its reason, and both coverage levels with any uncovered branch named; without the list the build is not reported complete.

**Open the report with what the user can open**: the command that starts the surface and its address, the folder of the last round's screenshots, and the deployed address once the deploy is allowed; a build with no review is called unreviewed in that first line.
Next come the path taken and every step that did not run, and why; then the batch, escalations first (`plan-project`, Plan with no user present).
What the user must read or decide stays within one screen (`review-project`, Report).
**Report what the build cost** from `costs.csv`, per stage and per model, beside the estimate given before it started, and point at each record, naming anything `DEPENDENCIES.md` gained since the plan.
