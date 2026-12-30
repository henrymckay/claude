---
name: review-project
description: >-
  Proof before work is called done, and a fresh reader — a project against its
  plan, tests, the skills, releases, docs and safety, a live one kept running,
  a letter or claim against its sources. Load it before work people rely on,
  code or not, is sent, served or called finished, before a review, audit or
  upkeep round, and before fixing a review's findings or a live job's failure
  — even if the user says "is this up to date" or "I'll send it tonight". In a
  plugin repo, load review-plugin first.
---

# Review the project

Has finished work read by someone who did not make it, then fixes what they find: a project against its plan, the skills and its tools' current state, or anything else about to be sent (a claim, a letter, accounts) against the request and its sources.
**Work that is not a whole project needs four sections: Prove it, Get a cold read, Report and Fix.**
The rest are a project's checks, layered on `plan-project`, `secure-project`, `make-decisions` and every skill the code falls under; `review-plugin` extends them for a Claude Code plugin.
Three mistakes account for most weak reviews: reading code instead of running it, reporting a preference as a defect, and fixing everything in one sweep that nobody looks at again.

**In an existing project, review against its own conventions**, and against the skills where it follows them, has none or is being rewritten (`plan-project`, Pick up an existing project): a convention of its own that causes a fault is a finding, a house rule it never adopted is not.

## Prove it

Nothing is called done without proof, whatever its size, and a proof is something run or read this session, never a belief:

- **It was used for real** — the command run, the page opened, the letter read against its facts — not only tested.
- **It does everything asked** — held line by line against the request or the plan, each limit and correction of the user's included.
- **It breaks nothing that worked** — what passed before the change still passes, and a fixed bug leaves its regression test (Fix).
- **It agrees with an independent source on each fact that matters** — a figure, a date, a rule, a name (`build-project`'s `references/gate.md`, Check a derived figure).
- **It stands up to a fresh reader**, where somebody will rely on it (Get a cold read).

`plan-project`, Size the job first, says which of these a small or middle job takes.
The reply says which proofs ran and what each showed, and names what was not checked and why, since silence reads as a pass.

## Get a cold read

**Before work somebody will rely on (a project, full-path milestone, letter, claim, or page whose facts matter) is sent, served or called finished, and so before the reply that hands it over, have a new `manage-project:reviewer` agent read it**, on what `choose-model` gives a judgement, code or not, whoever asked for it; a chat answer or a small job needs none, and a middle one gets one short look.
A page is also used on screen by `build-project`'s `evaluator`: this reader checks its facts, that one its use, and neither stands in for the other.
 Fresh readers found 17 bugs in one build whose tests passed.

- **Give it the finished work, the plan or the request in the user's words, and the sources**, never your conclusions, which it would tend to confirm.
- **Scale it to the work**: minutes for a one-page letter, the checks below for a project.
- **Start it even when told to "do the work yourself"**, which forbids passing the work on whole, not a second reader.
- **Put the rules themselves in the brief where it may not read the skills' directories**, and report a read that never saw the standard as partial.
- **Hand a whole project's checks, from Set the standard to Check documentation, to one `reviewer`**, with the repository, the plan and this file's path.
It changes nothing and starts no agent, so the session meanwhile runs `/code-review`, the security review and, except on `build-project`'s small path, a second reader, given the files and the standard but not the findings, who says what breaks the plan or the skills; the session writes what a check changes (an untick, a record's row) and sees to the fixes (Fix).
- **Verify each finding, a reader's or your own, by re-running its evidence** — open the line, run the command, redo the sum — before fixing or reporting it, since an agent's mistakes read as confidently as its catches; `/code-review` and `claude-security` have already had theirs confirmed.

## Set the standard

Judge against the plan and the conventions the opening gives the project, never taste.

- **The plan** — the requirements, decisions and Not yet of `PLAN.md`.
Without one, take the goal from the README and the conversation, skip Check against the plan, and report that.
- **The skills** — invoke each one the code falls under, and read the project's own `CLAUDE.md`.
- **Record each finding** with an ID, its evidence (a file and line, or a command and its output) and the requirement, rule or source it breaks, quoted.
One that cites none ("a dataclass would read better") is a preference: label it so, or drop it.
- **A challenge is neither defect nor preference**: a house pick or recorded decision that evidence — a measurement, current docs, a comparable tool — shows fits this project badly.
Report it with the evidence and a proposed change.

## Check against the plan

- **Every requirement is built and cited by a check** in Verification; one nothing cites is unbuilt until shown otherwise.
- **Every ticked milestone is true** — run its check, and untick one that fails.
- **Nothing in Not yet has been built**, and every decision is honoured; structure ahead of its requirement is a finding, except a name, key or parameter a decision records as an axis held open (`make-decisions`, Decide from the general case).
- **Nothing unasked is there, and the work is in one style**: a feature, option or file no requirement names and code nothing runs are findings, and so is a second style beside the project's own.
- **Open holds nothing stale** — an assumption the code settled, a question already answered.

## Check correctness

- **Run the whole suite** and read every failure and warning.
- **Run the real surface** — every command, endpoint or screen against real input — and read the counts, not the exit code (see `write-tests`).
- **Measure what the plan budgets** — time and memory on input of the size Inputs gives, against each performance requirement.
Without a budget, time the real surface and flag only what is slow at its real input size, profiling before naming a cause.
- **Hunt for bugs with `/code-review --include-pre-existing`** on the codebase rather than a diff, typing the level the user named or `choose-model` gives a judgement, within any cost limit: with none typed it reuses the last one, and without the flag it hides faults older than the change (docs, code-review-local, 2026-12-30).

## Check safety

**The project keeps `secure-project`**: every input and output classed and nowhere its class forbids, no secret in the tree or its history, and the dependency audit and the security review clean, run as its Review it says.

## Check the tests

- **Measure branch coverage** with the toolchain's own command (`setup-python`, Libraries), check the report shows the package's import lines as run before trusting its number, and hold it to `write-tests`' two levels (Coverage and speed).
- **Read *which* branches are uncovered**; a high percentage over tests that assert nothing is a finding.
- **Hold the suite to `write-tests`** — above all that each fixture can exhibit the failure its test looks for, and every overridden library default is pinned by its effect.

## Check against the skills

Where the skills are the standard (the opening), read the layout against `setup-python`, the layers against `structure-python`, the drivers against `write-entry-points`, and the code against `write-python` or `write-typescript`, `be-functional`, `use-polars` for frames and `write-sql` for queries.
A rule broken under a `PLAN.md` decision naming the skill is not a defect; it can still be challenged.

## Check modernity

- **Dependencies at their current releases** — under `setup-python`'s toolchain, `uv tree --outdated --depth 1`; in each TypeScript package, `npm outdated` (`write-entry-points`' TypeScript reference).
Read the changelog before recommending a major upgrade.
- **No deprecated APIs** — run the suite with deprecations as errors (for `pytest`, `uv run pytest -W error::DeprecationWarning`).
- **The latest stable language** — `requires-python` and the syntax it allows.
- **No superseded tool or library** — compare with `setup-python`'s house picks and the pre-commit revisions.
- **Each house pick still stands** — check its standing since the skill was written, and challenge one that no longer fits.

## Check documentation

- **The README matches the code and the plan** — run its commands as written, check each claim about an outside tool against that tool's current docs, and read it against Decisions: a section on something a decision, proposed or signed off, removes is a finding even while the thing exists.
- **The project's `CLAUDE.md` is current** — no stale path or command, no default Claude follows anyway, nothing a skill contradicts; judge it and the README whole by `write-markdown`, for length and organisation too.
- **The records are true** (`build-project`, Keep the records) — `DEPENDENCIES.md` lists every secret the code, its workflows and its settings read, every host in Runs on, every tool the README's setup installs and every connector, plugin, skill and language server relied on, each at the version `claude plugin list` now shows and vetted (`secure-project`, Vet a plugin), and nothing that has gone; each account's running cost and usage, read again from the provider, are inside the tier the plan relied on, a service near or past its limit being a finding; `verification.csv`'s last row for each line agrees with the review's own run, itself appended with the stage `review`.
Create records the project predates, as that section says, in a project of the user's own.

## Keep a live project running

A project that deploys or schedules something is reviewed while it runs, not only when it is built: as often as its plan's Upkeep line says, monthly where it names nothing, and whenever a run fails.
**Something has to start each round**, or a credential expires unseen: where the Upkeep line names no scheduled task, calendar entry or reminder, propose one, with its line in `DEPENDENCIES.md`.

- **A failure is read from the job's own output** by the owner or a session they start (`run-unattended` says what a failed run leaves): find the cause before changing anything, and propose the fix as a pull request with the failing case as a test.
Nothing is changed by hand on the host, and the owner's merge deploys it.
- **Update dependencies in one pull request each round**, the suite and a real run passing (Check modernity), and at once for a security advisory (`secure-project`, Review it).
- **Act on each date in `DEPENDENCIES.md`**: tell the owner of a credential nearing its rotate-by date or an account nearing its tier's limit, with the step to take, before the date and not at the failure it causes; rotating at the issuer is the owner's step.
- **Check that what is live is what was merged**: the deployed version against the default branch, the last scheduled run and its result, and the way back the plan tried.
- **Record the round** as `review` rows in `verification.csv`, with any change to `DEPENDENCIES.md`; a project nobody uses any more goes to `retire-project`.

## Report

**Put first, within one screen and in plain words, what the user must read or decide**: what was done, what is not proven and what waits for them; the detail follows or stays in the records.
Rank the findings by what they would change — a wrong answer before a missing test, a missing test before a style breach.
Separate defects from judgement calls and challenges, list the checks skipped and why, and back every pass and every fix as `build-project`'s Close it says.
For a letter or a page, two lines of the reply will do: what was found and changed, and what the user must settle.

## Fix

Fix the defects yourself, or through a new `builder` where the milestone was handed to one (`build-project`, Decide who builds), without waiting, in ranked order, and settle each judgement call or challenge that has a precedent or is cheap to undo, recording it as `make-decisions` says.
What that skill escalates waits for the user's reply to the report, a change to a requirement or signed decision in `PLAN.md` above all.

- **A bug gets a regression test** that fails before the fix and passes after.
- **Commit each fix on its own** (see `use-git`).
- **Re-run every check at the end**; in a build, the acceptance run is that re-run for each check it holds (`build-project`, Finish the build).

**Then have the fixes looked at again, before anything is called done**, a letter's as much as code's, and whoever wrote the review: give a new `reviewer` agent the fixes and the findings they answer, never your account of them.
Only a fix to spelling, punctuation, layout or, in a letter, wording that moves no fact, amount or argument needs no second look.
**That second look is the last, unless it finds a fault that changes the result**: fix that, have a third read it, and report what still fails.
Anything smaller is fixed and named in the report.

Last, bring `PLAN.md` and the README up to date, and report what changed in behaviour, the calls made while fixing, and what was left, and why.

**In autonomous mode the report is the batch** (`plan-project`, Plan with no user present, which also rules assumptions and outward actions): leave what would wait in the report, with a recommended answer.
