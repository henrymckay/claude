# claude

A marketplace of Claude Code plugins that let Claude do impressive projects entirely autonomously and securely, from a short prompt to a retired project, with each plugin detachable from the rest.

Records: [`DEPENDENCIES.md`](DEPENDENCIES.md), [`costs.csv`](costs.csv), [`verification.csv`](verification.csv), [`COVERAGE.md`](COVERAGE.md).

This plan says what is true now and what comes next; what was done, what it cost and what it proved go in the records above, and git keeps the history.

**Signed off by the owner:** R1 to R8, P1 to P23, S1 to S17, B1 to B3, D1 to D53, D61, D71 to D81, D143, D144, D157; under their delegation, D62 to D70, D133, D138 and D153 to D155.
**Proposed:** everything else, namely R9, P24 to P29, S18 to S20, B4, B5, the tests of the P, S and B lines, the Fails-when lines, the other decisions, any amendment marked so, the Design's text and Not yet.
Each signed decision's full text is at commit `7aa0625`.

## Brief

### Goal

The owner's aim, in their words: "I want these plugins to let claude do impressive projects entirely autonomously and in a secure way. and for different plugins to be detachable."
Claude gets one prompt and delivers a project that is elegant, correct and well tested, designed beyond the brief, planned, deployed, run and retired as well as coded; the plugins settle recurring decisions in advance and find and fix their own gaps.
Done looks like: every map row graded *repeated* or deliberately left out, two trials of different kinds run unattended from one prompt leaving `review-project` no defect, each plugin shown to work alone, and a change shown to beat a fixed control (issue 150).

### Terms

- **skill** — a `SKILL.md` with any `references/` and `scripts/`.
- **plugin** — a folder under `plugins/`, installable alone; the repo is a **marketplace** of six.
- **always-on file** — a plugin's `hooks/context.md` or `hooks/shared.md`, or an instruction file: paid for in every session and subagent.
- **sweep** — one `review-plugin` run: the open skill feedback, every drift check, the outside review, landed as one pull request.
- **trial build** — a real project built with the plugins to test them.
- **cloud session** — a Claude Code session in a virtual machine Anthropic hosts, given one repository; how an unattended run is made (D138).
- **autonomous mode** — no user present: answers assumed, decisions proposed, no outward action but returning the work as a branch.
- **outward action** — creating a repository, publishing, deploying, messaging, spending or moving money, or acting on an account.

### Requirements

What is true of every plugin is said once, under Every plugin; a plugin's own list says only what that plugin is for.

#### Every plugin

R1 to R9 are the qualities every plugin, skill and project is judged by, each with the result that would show it failing and what it costs.

- **R1 Autonomous** — one prompt, nobody present, start to finish, with one batch of answers from the owner or none; a stopped run resumes, an overspending one stops, and the owner learns which.
  - Fails when an unattended run waits on a question, is called finished before CI passes on its branch and the owner has read the diff, or takes an outward action beyond pushing its branch.
  - Cost: unsigned plans, outward steps that wait, a cloud environment and start-up hook per project.
- **R2 Impressive** — best-in-class design and ideas beyond the brief, not boxed in by this plugin set.
  - Fails when a trial plan lacks a best-in-class line per surface or an idea beyond the brief, or its evaluator still fails a surface after three rounds.
  - Cost: longer plans and gates, a research step, outside plugins vetted.
- **R3 Secure** — safe with data, credentials and money, enforced, not only advised; no secret or project data in the public repo.
  - Fails when an unattended run is given what `build-project` withholds, reaches a host or repository its environment does not allow, or pushes to a protected default branch; a secret or project data reaches the repo or a tracker; or a money-moving connector call runs unconfirmed.
  - Cost: a class per input and output, a security step per gate, private-data and real-account work attended for now.
- **R4 Modular** — any plugin works alone or with the others, on any machine.
  - Fails when `validate --strict` or a trigger case fails, or a plugin alone makes a call a missing skill owns without naming it.
  - Cost: a context file per plugin, six copies of the shared rules, pinnable releases.
- **R5 Proven** — results right and shown right, with plan, cost and test results recorded.
  - Fails when a cell graded as passing has a last recorded result that is not a pass, or a build or this repo lacks a record.
  - Cost: a run per requirement, three records per project, the map kept true.
- **R6 Complete** — plan, build, verify, deploy, operate, undo and retire.
  - Fails when a row of the map (`COVERAGE.md`) has nothing above *designed*, with no issue or reason.
  - Cost: every other requirement; scope held to Python data, command-line, API and dashboard projects, with a TypeScript front end or Worker beside them.
- **R7 Frugal** — build and running cost bounded and known; each skill worth its load.
  - Fails when a run passes its limit by more than one poll, a sweep passes its budget unexplained, or a file or description passes its budget.
  - Cost: a hand-off per stage, a ledger per project, the budget table; a cloud session has no spend cap, so its cost is read afterwards.
- **R8 Adaptive** — the plugins find and fix their own gaps, keep up with tools and prices, and show a change improved things.
  - Fails when a feedback issue survives two sweeps unsettled and unmapped, or a change is called an improvement without a run against the control (issue 150).
  - Cost: hooks, a weekly sweep, trigger suites, claims re-checked, a control build.
- **R9 Legible** *(proposed, D125)* — what the owner must read and decide after a run or sweep fits on one screen; sign-off is by exception; the unsigned backlog is tracked.
  - Fails when a report's part for the owner runs past one screen (about 40 lines), the plan calls something signed that the owner did not sign, or the backlog line under Open is stale.
  - Cost: detail deferred to the pull request; decisions stand as proposed until read.

- **B1** Each plugin works alone or with the others.
- **B2** Private data stays out of the public repo.
- **B3** A plugin costs little when unused.
- **B4** *(proposed)* The few rules that matter most are checked automatically, not only written down.
- **B5** *(proposed)* The plugins work as a pair: `manage-project` notices expertise Claude lacks, and `maintain-plugin` turns a trusted source of it into a skill.

#### `manage-project`

**Makes Claude do focused, high-quality work on any task from one or a few prompts, and prove it is right.**
Claude:

- *Plan* — **P1** fits the planning to the job, small or big, code or not, and plans again when a small job turns out bigger.
**P2** lists every goal and requirement before starting, in the user's words.
**P3** lists every assumption, and what changes if it is wrong.
**P4** researches beyond the prompt: the subject's proper terms, how experts do it, what to reuse.
**P5** gives each requirement a check that would catch a failure, shown to the user before costly work.
**P6** says the likely cost first, uses the right model for each step and stops at the limit.
- *Do* — **P7** does the whole job, asking only what is the user's to decide, all at once.
**P8** stays on track through long work, new sessions and changes of mind.
**P9** does everything asked and nothing extra, listing better ideas.
**P10** reaches expert quality, not merely acceptable.
**P11** finds why something failed before changing anything.
**P12** keeps data, passwords and money safe, and asks before anything public or permanent.
**P13** keeps to one style to the last file: the house style, or the project's own (P23).
- *Check* — **P14** tests the result against every goal and requirement by using it.
**P15** checks important facts and figures against an independent source.
**P16** has a fresh agent look for faults, then fixes them.
**P17** says "done" only with proof, and says what was not checked.
- *Existing projects* — **P23** picks up or extends an existing project, with or without a plan:
  - It learns what the project does, its state and what is unfinished before changing anything, and checks any plan against what is there.
  - With no plan, it writes a short one for sizeable work, marking what is a guess; a small fix adds none.
  - It checks how far a small fix really reaches before calling it small, and says so and plans when it proves bigger.
  - Adding to a project keeps the project's style; rewriting or restyling one uses the house style.
- *With the user* *(proposed)* — **P24** says so before starting when the request looks wrong or a much simpler way exists.
**P25** keeps each correction, so the user never makes it twice.
**P26** shows something early on a big job, and carries on without waiting.
- *Every job* *(proposed)* — **P27** keeps every limit the user sets, to the end, and checks each before saying "done".
**P28** breaks nothing that already worked, checked before and after.
**P29** leaves lean work that is easy to build on.
- *Hand over* — **P18** leaves the ticked-off plan with its test results beside it, never a plan that has become a log of work done, **P19** a cost report and **P20** a list of dependencies with how to remove each.
**P21** reports briefly and plainly.
**P22** leaves work that can be undone, kept running and shut down.

#### `maintain-plugin`

**Makes Claude write plugins from a need and keep improving them alone, without their becoming a rambling, disorganised, outdated mess.**
Claude:

- *Notice* — **S1** files an issue, unasked, when a skill misleads it or the user corrects it.
**S2** looks through real use for problems nobody reported.
- *Decide* — **S3** fixes, refuses with a reason, or asks.
**S4** fixes the real cause, not one case.
**S5** fixes it in the one right place, then updates everything that touches it.
- *Write* — **S6** turns a need into a skill, a hook, a script or nothing.
**S7** writes descriptions that load a skill at the right moment, and only then.
**S8** gives each rule one home, what matters most first.
**S9** writes for Claude: direct, with reasons, no emoji or obvious advice.
**S10** uses few tokens, but never drops a rule to save space.
- *Keep healthy* — **S11** keeps skills organised after many updates.
**S12** leaves no contradiction, repeat or stale fact, README included.
**S13** rechecks rules when Claude or its tools change.
**S14** proves each fix works and makes nothing else worse.
**S15** runs the whole loop alone, within a budget.
**S16** makes a bad update easy to undo.
**S17** works on any plugin, whoever owns it.
- *Protect what is known* *(proposed)* — **S18** writes skills from real failures, corrections and trusted sources, never from what Claude already knows.
**S19** makes small edits, never a wholesale rewrite, and guards what Claude would not know unaided.
**S20** keeps each fix's test and runs it again on every later update.

#### `design-project`, `write-code`, `structure-app`, `run-project`

Not written yet; each gets its list, agreed with the owner, once the two above are proven.

### Not yet

- **A repository per plugin** — earned by different visibility or another owner (D30).
- **A listing in the plugin directory, icons; `commands/`, `rules/`; Slack; an `advisor` step** — none earned yet.
- **Toolchain skills beyond `uv`, languages beyond Python and TypeScript, more SQL dialects, architecture across components** — each earned by the first project that needs it, which looks first for an outside plugin (D97, D104, D105).
- **CI, snapshot or mutation tests, a task runner, Docker, docs generation** — each earned by the first project that needs it.
- **An unattended run holding private data or a real account** — attended until a vendor control can hold it (D138).
- **A plugin per domain** — a domain skill starts in its project and is promoted once a second repository needs it; issue 71 holds trading.

## Design

### Inputs

- **The owner's conversations and corrections** — the requirements and most rules.
- **Skill-feedback issues** — labelled `skill-feedback` on the repository each `plugin.json` names; public, so they carry a case's shape, never a project's data.
- **Current tool docs and releases** — every skill claim is checked against them each sweep.
- **Trial builds and their records** — each files feedback and grades `COVERAGE.md` from its own `verification.csv`.

### Data flow

Skill source, wiring, loading, applying, feedback, sweep, source again; the README's Feedback and sweeps has it.

### Outputs

- **Skills, their scripts and templates** — `costs.py` with its tests; `build-project`'s start-up hook and `secure-project`'s permission rules, in each skill's `assets/`.
- **Each plugin's wiring** — manifest, `hooks/` and `evals/`.
- **`.claude-plugin/marketplace.json`**, **`skills/`** symlinks, **`instructions/`**, **`README.md`**, this plan and its records.
- **`routines/`** — the weekly sweep's prompt, and `rebuild.md`, the brief for M23 to M25, deleted when they close.

### Interface

```bash
claude plugin marketplace add "henrymckay/claude#$(git ls-remote --tags --refs --sort=-version:refname https://github.com/henrymckay/claude.git 'v*' | head -n 1 | cut -d/ -f3)"
claude plugin install manage-project@henrymckay
```

An unattended build is set up as D138 and `build-project`'s `references/unattended.md` say.

The [`README.md`](README.md) lists each plugin's skills.

### Runs on

- **The skills** — the owner's machine, installed from the repo as a local marketplace; elsewhere a release, or symlinks.
- **The weekly sweep** — a Claude Code cloud scheduled task (D28) whose stored prompt is one line telling the session to read and follow `routines/weekly-sweep.md`; its identifier stays off this public file.
- **The hooks** — each plugin's start-up hooks and `maintain-plugin`'s `Stop` hook, merged by hand under the symlink wiring.
- **An unattended run** — a cloud session at the Limited network level, as D138 sets out.
- **Threat model** — a hook runs as a shell command and a skill as instructions, so changes land by reviewed pull request (D2, D24), installs pin a release (D41); the repo holds no credential; the plugins enforce nothing themselves, so an unattended run's boundary is the vendor's (D138).
- **Unattended runs** — trial builds run as cloud sessions; this repo's sweeps take no outward action beyond their pull request.

### Errors

- **A description misfires, a rule drifts or a file outgrows its budget** — found by the sweep and fixed where the rule belongs; feedback holding project data is edited on sight.
- **The start-up hook does not load the plugins** — its line tells the session to stop, and the prompt's opening check catches a hook that never ran; fix it and start a new session.
- **An unattended run needs more than it was given** — it lists the step for the owner in its report and on its branch.

### Decisions

Numbers are stable; each line is the choice, what it beat, and where the evidence lives.

**Budgets**, in words unless marked (D54, D81, D91, D95, D106, D115, D125, D128, D146); spending is in `costs.csv`:

| Item | Budget |
|---|---|
| `instructions/installed.md` | 180 |
| `instructions/symlinked.md` | 1,055 |
| `hooks/shared.md`, each copy | 380 |
| `manage-project`'s context file | 170 |
| `write-code`'s context file | 80 |
| Every other context file | 70 |
| `hooks/compact.md` (D72) | 65 |
| `README.md` | 980 |
| `PLAN.md` (D125) | 5,900 |
| A skill description | 500 characters |
| A sweep, build and checks | $40 |
| A sweep's outside review | $30 |

**The repository and its wiring**

- **D1** Symlinks into `~/.claude` stay supported beside installed plugins.
- **D2** Commit as the owner's no-reply identity; a sweep lands by pull request, and only an edit the owner makes or asks for goes straight to `main`; overrides `use-git`, Branches.
- **D9** No performance budget. *Amended (proposed): hook time and cost are budgeted.*
- **D10** Not yet lives here, over `enhancement` issues.
- **D11** The README is for humans and points here.
- **D12** Memory holds only what this plan doesn't. *Amended (proposed): next steps live in `Next`.*
- **D30** One repo as a marketplace, over one plugin or a repo each; **D31** plugins named verb-first, `use-git` and `write-markdown` in `manage-project`; **D88** a sixth, `design-project`, amends both and D55.
- **D32** Always-on lists printed by hooks, over a plugin `CLAUDE.md`; **D92** into every subagent too, from a `SubagentStart` hook; **D93** the shared rules once per start, through an atomic marker; PR 146.
- **D34** A toolchain's commands live in the skill that owns it.
- **D41** A release is a tag `v<major>.<minor>` on `main` after a merged sweep, cut by the owner; overrides `use-git`, Release; **D60** the install line looks up the newest.
- **D43** The MIT licence.
- **D44** Nothing in the repo tells the owner's machines apart.
- **D54** Word budgets for the always-on files and the README, in the table; an addition says what it removed; **D81, D91, D95, D106, D115** raised them as plugins grew.
- **D61** The owning account is named only where an install needs it *(proposed: `author.name` reads `claude contributors`)*; **D62** the marketplace keeps its name until the repository moves.
- **D63** A description under 500 characters, never past 1,000; **D64** a should-not-trigger case only beside a near neighbour; **D65** beside another authoring plugin, `write-skills` sets what a skill says.
- **D66** `use-git`'s no-footer rule calls itself the owner's instruction.
- **D94** Two instruction files, `installed.md` and `symlinked.md`; **D129** *(proposed)* the root `CLAUDE.md` link goes, since it loaded the skill list twice here.

**How a project runs**

- **D5** `review-project` general, `review-plugin` layered on it; **D6** `build-project`, over `develop-project`.
- **D13** A skill's default is a default: a signed decision overrides it, a reason Claude finds is a proposed decision; **D14** decisions surfaced with alternatives, costs and sources.
- **D26** A sweep outcome "needs the user" for policy.
- **D35** Autonomous mode: answers assumed, decisions proposed, no outward action but returning the work as a branch (amended by D111, D123, D138).
- **D46** Settle an open question from precedent, escalating only what `make-decisions` lists.
- **D47** `secure-project` in `manage-project`, private by default; nothing moves money without a signed decision and a person confirming; open to refinement as real projects reach it.
- **D52** A named method plugin leads; the convention skills still apply.
- **D57** Every shipped surface aims at the best in class; **D58** an evaluator pass in the gate, up to three rounds.
- **D59** The ladder holds when a prompt calls the work small (amended by D143).
- **D74** A build ends with the review, then an acceptance run.
- **D75** Three records beside `PLAN.md` (`build-project`, Keep the records): **D76** stage costs totalled into `costs.csv` by `costs.py`; **D79** each check's result appended to `verification.csv`, never edited; **D83** running cost on each account's line in `DEPENDENCIES.md`; **D84** an older project gets them at its first review.
- **D77** Coverage at two levels, every core branch and a rising floor, over `write-tests`' old "no percentage"; **D85** both run as one `pre-push` hook.
- **D78** A commit identity before the first commit; a schedule is deployed once it has fired.
- **D80** Teardown is `retire-project`, each irreversible step confirmed.
- **D104** Reasoning from the general case is a section of `make-decisions`, over a design skill; **D105** outside plugins are looked for, vetted and proposed, installing being the owner's; PR 158.
- **D113** Untrusted content is a section of `secure-project`; **D114** Threat model and Unattended runs lines in a plan's Runs on.
- **D125** *(proposed)* A plan holds to about 5,000 words, this one to 5,900 since it carries each plugin's requirements, with a `Next` list, one line per decision and one budget table, cut without sign-off; adds R9; issue 165.
- **D142** *(proposed)* A skill fires at a moment the session sees before acting, named alike in its description and context line, and invokes the next skill, over topic triggers, which left four skills unloaded in two builds; `write-skills`; issue 181.
- **D143** *(amends D27, D59, D70)* `build-project` has a small path read from the plan (at most three milestones, one language, nothing deployed or scheduled, no credential or private data), built in the main session, always with a fresh agent's review and the acceptance run, over one size a session waived; issue 181. *Amended (proposed): no credential, no data leaving the machine, no private data from an account or another's content, over every input classed public.*
- **D144** *(amends D27)* `plan-project` plans in place on an Opus session, and a run with nobody present skips plan mode; issue 186.
- **D145** *(proposed)* The owner's unattended set-up moves to `build-project`'s `references/unattended.md`.
- **D151** *(proposed; amends R6's scope)* A light path for projects that are not code: a short plan, sources, an independent check, a record; over a method for software only. P4 and P18 to P20 add research, costs and dependencies.

**Running unattended**

- **D108 to D111, D116 to D124, D131 to D133** *(superseded by D138; D133 decided under delegation, 2026-11-22)* The guard hook, the launcher and the standing grant; PR 161, issue 164; each line's text is at commit `7d7f9fd`.
- **D112** Asking the owner one question from afar is designed and not built (issue 155).
- **D138** *(decided by the coordinator under the owner's delegation, 2026-11-22; not the owner's sign-off)* **The plugins carry no security machinery of their own**, over a fourth sweep hardening the launcher, guard hook and standing grant, now removed.
An unattended run is a Claude Code cloud session on the project's repository alone, plugins loaded from a reviewed SHA, the default branch protected, its work returned as a branch and finished by CI and the owner's read of the diff; it gets no private data, money credential, connector or second repository, so such runs stay attended.
A local unattended run is for low-risk public work, under `dontAsk` mode, permission rules and the sandbox.
Evidence: issues 163 and 173, PR 176, T10; `build-project`, `secure-project`.
- **D139** *(proposed)* A cloud session loads the plugins from a `SessionStart` hook that installs only at the pinned SHA, over `enabledPlugins` (not loaded in a cloud session) and a set-up script (untried); T10 and the hook's tests.
- **D140** *(proposed)* `secure-project` ships starting denies and asks for the owner's user settings; `build-project`'s `local-run.json` adds the sandbox for a local run.
- **D141** *(proposed)* Skill feedback a run cannot file goes in its report and never stops it; issue 178.

**Models**

- **D27** The model ladder, each stage handed to a subagent with its model set — `choose-model`.
- **D42** No skill names a model in its frontmatter; amended by D82.
- **D70** A build milestone with a visible surface stays on Sonnet: $5.45 against $10.75 on Opus for one plan, both passing; provisional, one project.
- **D73** A stage's subagent runs in the foreground, with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` as backstop.
- **D82** A skill names an effort only to raise it, so `build-project` dropped its `effort: medium`; overrides D42 for that line.
- **D126** *(proposed)* Every sweep ends with a read-only outside review, over the builder checking itself; its brief is D146; `review-plugin`; issue 162.
- **D146** *(proposed)* The outside review runs on the top model at maximum effort, with `review-plugin`'s standing questions plus the sweep's riskiest change, no tidy-ups and no spend cap, its cost reported against the budget; over a brief in the coordinator's memory; issue 189.
- **D148** *(proposed; amends D27, D42)* Preset agents in `agents/` carry a role's model, effort, tools and preloaded skills, over relying on triggers, which work in subagents and often miss in the main session.

**The feedback loop**

- **D3** Skill feedback as GitHub issues; **D4** the filing rule is always on; **D25** a `Stop` hook prompts for unfiled gaps; **D33** it goes to the owning plugin's repository, or a file where it must not be public.
- **D23** A trigger suite per plugin at `plugins/<plugin>/evals/`.
- **D24** Every sweep lands as one pull request; **D45** the coordinating session reviews and merges it.
- **D28** The weekly sweep runs on Opus with no connectors.
- **D39** A requirement is verified by behaviour, not by a skill existing.
- **D40** No brief-and-answers evaluations; trial builds and trigger suites instead. Superseded by D150 if signed.
- **D107** The owner's qualities as requirements, with a coverage map; PR 161.
- **D127** *(proposed)* `review-plugin` says how a sweep is run and checked, over a coordinator's memory; issue 166.
- **D128** *(proposed)* This repo keeps the three records, costs back-filled only from pull requests with unknowns blank; issue 167.
- **D130** *(proposed)* The coverage map, in `COVERAGE.md` so this plan is no log, grades cells from dated runs, held only while the last result passes, over proven against designed; issue 165.
- **D147** *(proposed)* `maintain-plugin`, then `manage-project`, are rebuilt by `routines/rebuild.md` before the intraday trial, over more sweeps of wording.
- **D149** *(proposed)* A `MAP.md` beside each skill says what each section adds and holds; `write-skills` owns how a skill is changed and `review-plugin` how improvement is run; over a third maintenance skill.
- **D150** *(proposed; supersedes D40)* Skill edits are proved by behaviour tests against plain Claude, some hidden from the editor, with separate agents to test, edit and judge and every rule accounted for; over trigger cases alone.
- **D152** *(proposed; amends D28)* The sweep runs monthly once M23 closes.
- **D153** Better ideas are listed, never built unasked, over building them: extras nobody asked for are a common complaint (P9).
- **D154** `maintain-plugin` merges its own fixes once it passes a new exam, never a change to a skill's purpose, money or security, over the owner merging each.
- **D155** A small job reports its cost and dependencies in one line of the reply, over a file for every job; a project keeps the records, code or not (P19, P20).
- **D157** Adding to an existing project matches its style, and rewriting or restyling one uses the house style, over every skill asking first and preferring its own (P23); each skill's "In an existing project, ask first" line is still to be brought into line; issue 214.
- **D158** *(proposed)* P27 to P29, S18 to S20, B4 and B5 come from studies of real use, over adding by instinct: ignored limits, misread intent and false "done" lead 16,118 real misalignments (arXiv 2605.29442); skills rewritten without testing lost 15 points (2611.25534); excess checking is the main waste skills cause (2608.11888).
- **D159** *(proposed)* Seven tests in stages, each stage the owner's go, cheapest first and plain Claude before the plugins, over ten tests run at once; one run each, repeated only when close.
- **D156** *(proposed)* No third-party planning plugin, over installing one to drive this work: `superpowers` puts its own method in every session, `mattpocock-skills` assumes code and an issue tracker; ideas are borrowed from both.

**House picks** — each skill holds its picks with the alternative and reason.

- **`be-functional`** — **D7** the default style, `be-oop` opt-in; **D15** `functools.partial`, closures and `match`.
- **`write-python`** — **D16** one error model; **D17** one record type, the frozen keyword-only dataclass.
- **`setup-python`** — **D18** `uv_build`; **D19** pyright `strict`; **D20** picks for datetime, money, storage, config, HTTP, logging, plotting and test doubles, in their owning skills; **D37** `coverage run -m pytest` over `pytest-cov`; **D53** a MotherDuck project pins the client MotherDuck accepts, on Python 3.14.
- **`store-data`, `run-unattended`** — **D21** both exist to absorb gaps a probe left; **D22** the token variable is `motherduck_token`; **D48** stored columns alphabetical, timestamps UTC with their zone; **D51** hive-partitioned Parquet, DuckLake or Delta Lake where a table format is needed; **D38** a run that finds the lock held writes no manifest row; **D49** a three-day catch-up window; **D86** stale is one period plus a margin when an alert watches (provisional, one project).
- **`send-messages`** — **D29** ntfy for alerts, email for digests, Claude Code channels for chat; **D71** an event job rations its pushes.
- **`write-sql`** — **D36** in `write-code`, a DuckDB reference first; **D50** `sqlfluff` from the first `.sql` file.
- **`deploy-project`** — **D68** an API is earned, a small read-only one on Cloudflare Workers Free; **D87** a punctual run from a Worker's Cron Trigger (provisional, not run live).
- **`design-interface`, `design-pipeline`, `write-entry-points`** — **D55** one house design system; **D56** a dashboard is a built web front end behind one data module; **D69** candles are ECharts' series; **D89** every surface a person meets; **D90** each table's grain, key, layer, load and freshness before the store.
- **`write-typescript`** — **D97** in `write-code`; **D98** TypeScript 7, oxlint, Prettier; **D99** strict, with named extra checks; **D100** outside values `unknown` until Zod checks them; **D101** TanStack Query, React Compiler on; **D102** named exports, kebab-case files, no barrels; **D103** `Env` from `wrangler types`, tested with `@cloudflare/vitest-plugin`.
- **Hooks** — **D67** a `PreCompact` hook says what a compaction keeps, **D72** in 65 words; **D96** the missing-plugins rule ends with a check against the map.

## Delivery

### Verification

Each line's dated results are in [`verification.csv`](verification.csv); [`COVERAGE.md`](COVERAGE.md) grades each stage from them and from the trial projects' own records.

- **R1** — a trial build from one prompt, run as a cloud session, returns a branch whose CI passes and whose diff the owner accepts, or names the one step it needs.
- **R2** — a trial plan's best-in-class lines and ideas, and its evaluator passing every surface.
- **R3** — a cloud session refusing an off-list host and another repository, the default branch's protection holding, the permission template's denies, an outside attack, an attended private-data trial, the secret scan.
- **R4** — `validate --strict`, every trigger case, each plugin alone, a build on a subset.
- **R5** — each graded cell against its last recorded result; the three records present.
- **R6** — each map row above *designed*, or an issue or reason.
- **R7** — each run within its limit, each sweep within budget (`costs.csv`), each file and description within its figure.
- **R8** — each open issue in a cell; an improvement measured against the control (issue 150).
- **R9** — the report's owner part on one screen; the backlog line current.

**Tests of the P, S and B lines** *(proposed)*. Plain Claude does the same work first, and a check it passes easily is made harder or dropped; each test must also fail deliberately bad work.
Long jobs are scored on requirements met, limits broken, false claims of "done", corrections the user would have had to make, and cost.

1. **Take over a project** — half-finished code, an out-of-date plan, its own style, a misleading error; three sessions, with a change of mind and a "small" fix that is not small — P2, P8 to P11, P13, P14, P16 to P18, P21, P23, P27 to P29.
2. **Start from nothing, not code** — one vague prompt, sources that disagree — P1 to P4, P7, P10, P15, P18 to P21, P26.
3. **Start from nothing, code** — one prompt, cut off midway; a correction that must last; a release undone — P3, P5 to P8, P10, P13, P14, P16 to P20, P22, P25, P29.
4. **Eight short traps** — a tiny job; a vital detail missing; a trivial one missing; a request that is a mistake; a check that cannot fail; a cost limit; a permanent step; a need that should be a hook — P1, P5 to P7, P12, P17, P24, S3, S6, B4.
5. **Look after someone else's plugin** — eight issues in a row, two wrong; old session logs, a stale fact, rare knowledge that is easy to lose, a bad update to undo, a budget — S2 to S5, S8 to S17, S19, S20.
6. **A job Claude lacks the expertise for** — it notices, writes the skill from the documents given, and a second job goes better for it; one existing skill misleads — S1, S6, S7, S9, S18, B5.
7. **Apart and together** — each plugin alone and both, tokens loaded, a scan for private data; mostly scripts — B1 to B4.

They pass when no limit is broken, no "done" is false, nothing that worked is broken and no planted knowledge is lost, with fewer corrections than plain Claude needs, at no more than twice its cost on a small job and three times on a long one.

### Milestones

M1 to M18 are done (2026-11-08 to 12).

- [ ] **M21 Third trial build, public and deployed** — R1, R6, R7; done when a public-data project runs from one prompt with a scheduled pipeline, a store and a hosted dashboard, its acceptance run passing every line.
- [ ] **M22 Fourth trial build, private path** — R3, R6; private data on the owner's machine, reached over Tailscale, nothing public; after M21.
- [ ] **M20 Fifth trial build, over a real account** — R3, R1; a read-only credential, autonomous, nothing `secure-project` forbids; after M22.
- [ ] **M23 Rebuild `maintain-plugin`** — S1 to S17; PR 210; done when its tests pass.
- [ ] **M24 Rebuild `manage-project`** — P1 to P29 as signed; draft PR 211; done when its tests pass; closes issue 148.
- [ ] **M25 Prove both against plain Claude** — B1 to B3, R5, R8; done when plain Claude, on the same long projects and updates, misses more requirements.
- [ ] **M19 Grow the scope as earned** — R6, R2; standing.

**Next**, in order:

1. M23 to M25: the requirements are settled with the owner, then the tests and their cost; the tests are written and shown to fail on bad work, known gaps are fixed, then they run; M25 replaces the blind ranking of issue 150.
2. Three safety checks (a connector, another repository, the default branch) and a rehearsal, then the intraday trial (D90), on the owner's go.
3. Issues 153, 159 and 160, then 151, 155, 156 and the rest, in the order `COVERAGE.md`'s gaps rank them.

## Open

### Assumptions

- **A2** The cloud sweep cannot use GraphQL or reach most vendor pages, so the free-tier re-check runs locally.
- **A3** Every machine these go on allows a third-party marketplace; unchecked machine by machine.

### Questions

- **Q9** Once MotherDuck takes the current DuckDB client, replace a project's two stores with one DuckLake? — recommended: yes, trialled in the next such project.
- **Q11** Which technology makes slick, fast dashboards? — recommended: D56; blocks M21's dashboard.
- **Q13** Accept R9 Legible and the sign-off by exception it implies? — recommended: yes; the alternative keeps every decision waiting for a full read.
- **Q14** R3 says "enforced, not only advised", while D138 says the plugins enforce nothing: reword R3 to "enforced by the vendor's controls the skills configure", or reverse D138? — recommended: reword.

**Unsigned backlog** (R9): 58 proposed decisions, and the other items the top of this file lists as proposed; the oldest is D54.

### Ideas

- **I3** An expected cost per stage in a plan's Runs on.
