# claude

A marketplace of Claude Code plugins that let Claude do impressive projects entirely autonomously and securely, from a short prompt to a retired project, with each plugin detachable from the rest.

Records: [`DEPENDENCIES.md`](DEPENDENCIES.md), [`costs.csv`](costs.csv), [`verification.csv`](verification.csv).

This plan says what is true now and what comes next; the records above hold what was done, its cost and its proof.

**Signed off by the owner:** R1 to R28 and the tests (2026-12-30; pull request 213 maps old numbers to new; R2, R8, R11, R18, R24, R25, R28 amended since), D1 to D53, D61, D71 to D81, D130, D143, D144, D157, D159, D163, D164 and the first half of D162; under their delegation, D62 to D70, D133, D138 and D153 to D155.
**Proposed:** every other decision, any change marked so, the Design's text and Not yet.
Each signed decision's full text is at commit `7aa0625`.

## Brief

### Goal

The owner's aim, in their words: "I want these plugins to let claude do impressive projects entirely autonomously and in a secure way. and for different plugins to be detachable."
Claude gets one prompt and delivers a project that is elegant, correct and well tested, designed beyond the brief, planned, deployed, run and retired as well as coded; the plugins settle recurring decisions in advance and find and fix their own gaps.
Done looks like: every stage of a project (R6) proven on two kinds of project or deliberately left out, two trials of different kinds run unattended from one prompt leaving `review-project` no defect, each plugin shown to work alone, and a change shown to beat a fixed control (issue 150).

### Terms

- **plugin** — a folder of skills under `plugins/`, installable alone; the repo is a **marketplace** of them, some kept in repositories of their own.
- **always-on file** — a plugin's `hooks/context.md` or `hooks/shared.md`, or an instruction file: paid for in every session and subagent.
- **sweep** — one `review-plugin` run: the open skill feedback, every drift check, the outside review, landed as one pull request.
- **trial build** — a real project built with the plugins to test them.
- **cloud session** — a Claude Code session in a virtual machine Anthropic hosts, given one repository.
- **autonomous mode** — no user present: answers assumed, decisions proposed, no outward action but returning the work as a branch.
- **outward action** — creating a repository, publishing, deploying, messaging, spending or moving money, or acting on an account.

### Requirements

R1 to R9 hold for every plugin, skill and project; a plugin's own list adds only what they do not say, and each other plugin gets its own once these two are proven.

**Every plugin**

- **R1 Autonomous** — one prompt, nobody present, start to finish, with one batch of answers from the owner or none; a stopped run resumes, and the owner learns that it stopped.
  - Cost: unsigned plans, outward steps that wait, a cloud set-up per project.
- **R2 Elegant and impressive** — the simplest design that does the whole job, finished to best in class, with ideas beyond the brief.
  - Cost: longer plans and gates, rounds of rework, a research step, outside plugins vetted.
- **R3 Secure** — safe with data, credentials and money, enforced by Claude Code's own controls, which the skills set up; no secret or project data in the public repo; asks before anything public or permanent.
  - Cost: a class per input and output, a security step per gate, private-data and real-account work attended for now.
- **R4 Modular** — any plugin works alone or with the others, on any machine.
  - Cost: a context file per plugin, a copy of the shared rules in each, pinnable releases.
- **R5 Proven** — results right and shown right: used for real, a result does everything asked, breaks nothing that worked, agrees with an independent source on the facts that matter and stands up to a fresh agent looking for faults.
Nothing is called done without that proof, and what was not checked is said.
  - Cost: a real run and a second agent per job, some work reported as unproven.
- **R6 Complete** — plan, build, verify, deploy, operate, undo and retire.
  - Cost: every other requirement; scope held to Python data, command-line, API and dashboard projects, with a TypeScript front end or Worker beside them.
- **R7 Frugal** — build and running cost bounded and known, said before it is spent and with the right model for each step; each skill worth its load, and a plugin cheap when unused.
  - Cost: a hand-off per model, the budget table; a cloud session has no spend cap, so its cost is read afterwards.
- **R8 Adds to Claude** — the plugins guide Claude, never boxing it in or making needless work: with them it is as creative, imaginative and thorough as without, gains from each better model and tool as it arrives, and each change is shown to improve on plain Claude.
  - Cost: hooks, a regular sweep, trigger suites, claims re-checked, a control build.
- **R9 Legible** — what the owner must read and decide after a job, run or sweep is in plain words on one screen; sign-off is by exception; the unsigned backlog is tracked.
  - Cost: detail deferred to the pull request; decisions stand as proposed until read.

**`manage-project`** makes Claude do focused, high-quality work on any task from one or a few prompts, and prove it is right.
Already asked of it above: ask once (R1), do expert work (R2), stay safe (R3), prove the work and be honest about it (R5), leave it easy to undo, run and shut down (R6), hold the cost (R7), report briefly (R9).

- **R10 Plans to fit the job** — sizeable work gets a plan and a small fix none, code or not, new project or old; a job is called small only once its reach is checked, and is planned when it proves bigger.
  - Cost: a look around before every small fix.
- **R11 Distils what is wanted** — before starting, from the conversation and research, the fewest goals and requirements that do not overlap and leave out nothing asked for, with every assumption and what changes if it is wrong.
  - Cost: a list to read before work begins.
- **R12 Knows the subject** — uses its proper terms, its experts' methods and what exists to reuse; where Claude lacks the expertise, it says so and finds a trusted source.
  - Cost: reading time on each new subject.
- **R13 Chooses its checks with care** — every requirement has a check that would catch a failure, in the cheapest set that catches the failures that matter most; the user sees the set, its cost and its gaps before costly work.
  - Cost: thought before the build, and small faults knowingly left unchecked.
- **R14 Turns to the user only when it matters** — says so before starting when the request looks wrong or a much simpler way exists, asks only what is theirs to decide, and on a big job shows something early and carries on.
  - Cost: assumptions stand until the user reads them.
- **R15 Stays on track** — every goal, limit and correction holds to the end, through long work, new sessions and changes of mind, so the user says each once.
  - Cost: notes kept current and read again.
- **R16 Picks up an existing project** — to finish or extend one, with or without a plan, it first learns what the project does, its state and what is unfinished, and checks any plan against what is there.
  - Cost: reading the project and running its checks first.
- **R17 Finds the cause first** — learns why something failed before changing anything.
  - Cost: a slower first fix.
- **R18 Fits the work it joins** — nothing unasked, easy to build on, and in one style throughout: the project's own when adding to it, the house style when starting, rewriting or restyling one.
  - Cost: better ideas wait for a yes.
- **R19 Leaves its records** — the ticked-off plan, never a log of work done, and beside it the test results, the cost, and every dependency with how to remove it.
  - Cost: three records per project, kept as the work goes.

**`develop-plugin`** makes Claude write plugins from a need and keep improving them alone, without their becoming a rambling, disorganised, outdated mess.
Already asked of it above: run the whole loop alone (R1), prove that a fix works and harms nothing (R5), undo a bad update (R6), keep to a budget (R7).

- **R20 Notices problems** — files an issue, unasked, when a skill misleads it or the user corrects it, and looks through real use for problems nobody reported.
  - Cost: a small model call after every reply, and past sessions read.
- **R21 Fixes the cause** — settles each issue with a fix, a reasoned refusal or a question, and a fix mends the real cause, not the one case.
  - Cost: more thought per issue than a patch.
- **R22 Turns a need into the right thing** — a skill, a hook, a script or nothing, made from real failures, corrections and trusted sources (R12's among them), never from advice Claude already follows.
  - Cost: a need with no source waits for one.
- **R23 Is there when needed** — each skill loads when it is needed, and only then, and is followed once loaded.
  - Cost: paid trigger cases for each skill.
- **R24 Writes for Claude** — simplified after every edit, with Anthropic's own tools; direct, with reasons, what matters most first, in few tokens and no emoji.
  - Cost: skills that are denser for a person to read.
- **R25 Keeps skills in order** — a skill's sections are planned from what it is for, and after any number of updates each still does its job, each rule has one home, and nothing is repeated, contradictory or out of date for Claude and its tools as they now are, README included.
  - Cost: a regular sweep, and the neighbouring skills read for each fix.
- **R26 Loses nothing** — no update drops a rule that still holds, to save space or in a rewrite, least of all one Claude would not know unaided.
  - Cost: slower tidying.
- **R27 Keeps each fix fixed** — its test is kept and run again on every later update.
  - Cost: a growing test suite, paid for at each update.
- **R28 Works on any plugin** — whoever owns it, the owner's included, keeping that plugin's own conventions.
  - Cost: no house convention can be assumed.

### Not yet

- **A listing in the plugin directory, icons; `commands/`, `rules/`; Slack** — none earned yet.
- **Toolchain skills beyond `uv`, languages beyond Python and TypeScript, more SQL dialects, architecture across components; CI, snapshot or mutation tests, a task runner, Docker, docs generation** — each earned by the first project that needs it, a skill only after a look for an outside plugin (D97, D104, D105).
- **An unattended run holding private data or a real account** — attended until a vendor control can hold it (D138), but for D163.
- **A plugin per domain** — a domain skill starts in its project and is promoted once a second repository needs it; issue 71 holds trading.

## Design

### Inputs

- **The owner's conversations and corrections** — the requirements and most rules; private.
- **Skill-feedback issues** — labelled `skill-feedback` on the repository each `plugin.json` names; public, so a case's shape, never a project's data.
- **Current tool docs and releases** — public; checked each sweep.
- **Trial builds and their records** — each files feedback and keeps its own `verification.csv`.

### Data flow

The README's Feedback and sweeps has it.

### Outputs

- **Skills** — the four coding plugins'; `develop-plugin` and `manage-project` ship from their own repositories.
- **Each plugin's wiring** — manifest, `hooks/` and `evals/`.
- **`.claude-plugin/marketplace.json`**, **`skills/`** symlinks, **`instructions/`**, **`README.md`**, this plan and its records.
- **`routines/`** — the weekly sweep's prompt, and `rebuild.md`, the brief for M23 to M25, deleted when they close.

### Interface

```bash
claude plugin marketplace add "henrymckay/claude#$(git ls-remote --tags --refs --sort=-version:refname https://github.com/henrymckay/claude.git 'v*' | head -n 1 | cut -d/ -f3)"
claude plugin install manage-project@henrymckay
```

The [`README.md`](README.md) lists each plugin's skills.

### Runs on

- **The skills** — the owner's machine, installed from GitHub; elsewhere a release, or symlinks.
- **The weekly sweep** — a Claude Code cloud scheduled task (D28), its stored prompt one line telling the session to follow `routines/weekly-sweep.md`; its identifier stays off this public file.
- **The hooks** — each plugin's start-up hooks and the `Stop` hooks of `develop-plugin` and `manage-project`, merged by hand under the symlink wiring.
- **Threat model** — a hook runs as a shell command and a skill as instructions, so changes land by reviewed pull request (D2, D24) and installs pin a release (D41); the repo holds no credential; the plugins enforce nothing themselves, so an unattended run's boundary is the vendor's (D138).
- **Way back** — a bad update is undone by reverting its pull request, and an install by pinning an earlier release.
- **Teardown** — uninstall the plugins and remove the marketplace; the repo and its records stay.
- **Unattended runs** — trial builds, as cloud sessions at the Limited network level (D138); this repo's sweeps take no outward action beyond their pull request.

### Errors

- **A description misfires, a rule drifts or a file outgrows its budget** — the sweep fixes it where the rule belongs; feedback holding project data is edited on sight.
- **The start-up hook does not load the plugins** — its line or the prompt's opening check stops the session; fix it and start again.
- **An unattended run needs more than it was given** — its report and branch list the step for the owner.

### Decisions

Numbers are stable; each line is the choice, what it beat, and where the evidence lives.

**Budgets**, in words, bullet and heading marks not counted, unless marked; spending is in `costs.csv`:

| Item | Budget |
|---|---|
| `instructions/installed.md` | 180 |
| `instructions/symlinked.md` | 1,300 |
| `hooks/shared.md`, each copy | 290 |
| `manage-project`'s context file | 510 |
| `write-code`'s context file | 80 |
| `develop-plugin`'s context file | 110 |
| Every other context file | 70 |
| `hooks/compact.md`, `after-compact.md` (issue 195) | 100 each |
| `README.md` | 1,040 |
| `PLAN.md` (D125) | 6,350 |
| A skill description (D63) | 500 characters |
| A sweep, build and checks | $40 |
| A sweep's outside review (D146) | $30 |

**The repository and its wiring**

- **D1** Symlinks into `~/.claude` stay supported beside installed plugins.
- **D2** Commit as the owner's no-reply identity; only an edit the owner makes or asks for goes straight to `main`; overrides `use-git`, Branches.
- **D9** No performance budget. *Amended (proposed): hook time and cost are budgeted.*
- **D10** Not yet lives here, over `enhancement` issues.
- **D11** The README is for humans and points here.
- **D12** Memory holds only what this plan doesn't. *Amended (proposed): next steps live in `Next`.*
- **D30** *(amended 2026-12-31)* Each area's plugins get a `claude-` repo of their own, listed here and pinned by commit, over one repo for all; **D31** plugins named verb-first, `use-git` and `write-markdown` in `manage-project`; **D88** a sixth, `design-project`, amends both and D55.
- **D32** Always-on lists printed by hooks, over a plugin `CLAUDE.md`; **D92** into every subagent too; **D93** the shared rules once per start; PR 146.
- **D34** A toolchain's commands live in the skill that owns it.
- **D41** A release is a tag `v<major>.<minor>` on `main` after a merged sweep, cut by the owner; overrides `use-git`, Release; **D60** the install line looks up the newest.
- **D43** The MIT licence.
- **D44** Nothing in the repo tells the owner's machines apart.
- **D54** Word budgets for the always-on files and the README; an addition says what it removed; **D81, D91, D95, D106, D115** raised them.
- **D61** The owning account is named only where an install needs it *(proposed: `author.name` reads `claude contributors`)*; **D62** the marketplace keeps its name until the repository moves.
- **D63** A description under 500 characters, never past 1,000; **D64** a should-not-trigger case only beside a near neighbour; **D65** beside another authoring plugin, `write-plugin` sets what a skill says.
- **D66** `use-git`'s no-footer rule calls itself the owner's instruction.
- **D94** Two instruction files, `installed.md` and `symlinked.md`; **D129** *(proposed)* the root `CLAUDE.md` link goes, since it loaded the skill list twice here.

**How a project runs**

- **D5** `review-project` general, `review-plugin` layered on it; **D6** `build-project`, over `develop-project`.
- **D13** A skill's default is a default: a signed decision overrides it, a reason Claude finds is a proposed decision. *Amended 2026-12-30, for R8: Claude builds on a better choice and reports it, asking first only where it is dear to undo, touches security or money, or overturns a signed decision. Proposed: a skill gives the aim and the reason, and fixes steps only where a real failure showed they matter; a model, effort, tool or count is a dated default, never a ceiling; safety, money and the user's limits stay fixed; issue 222.* **D14** decisions surfaced with alternatives, costs and sources.
- **D164** A rule enters a skill once Claude has failed without it, and may leave when a new model passes its case three times without it; the owner's choices, facts and safety are exempt (2026-12-30).
- **D26** A sweep outcome "needs the user" for policy.
- **D35** Autonomous mode, as the Terms say (amended by D138).
- **D46** Settle an open question from precedent, escalating only what `work-alone` lists.
- **D47** `secure-project` in `manage-project`, private by default; nothing moves money without a signed decision and a person confirming; open to refinement as real projects reach it. *Amended 2026-12-30: a project's own hooks, CI and `.claude/` are reported, anything outside confirmed; a force-push asks each time.*
- **D52** A named method plugin leads; the convention skills still apply.
- **D57** Every shipped surface aims at the best in class; **D58** an agent that did not make it judges it once, when it is finished (`manage-project`'s D218).
- **D59** A prompt calling the work small lowers no model (amended by D143).
- **D74** A build ends with the review, then an acceptance run.
- **D75** Three records beside `PLAN.md`: **D76** `costs.csv`, stage costs totalled by `costs.py`; **D79** `verification.csv`, each check's result appended, never edited; **D83** `DEPENDENCIES.md`, each account's running cost on its line; **D84** an older project gets them at its first review.
- **D77** Coverage at two levels, every core branch and a rising floor, over `write-tests`' old "no percentage"; **D85** both run as one `pre-push` hook.
- **D78** A commit identity before the first commit; a schedule is deployed once it has fired.
- **D80** Teardown is `maintain-project`, each irreversible step confirmed.
- **D104** Reasoning from the general case is a section of `plan-project`'s `references/settle-a-choice.md`, over a design skill; **D105** outside plugins are looked for, vetted and proposed, installing being the owner's; PR 158.
- **D113** Untrusted content is a section of `secure-project`; **D114** Threat model and Unattended runs lines in a plan's Runs on.
- **D125** *(proposed)* A plan holds to about 5,000 words, cut without sign-off, with a `Next` list, one line per decision and one budget table; this one to 6,350; issue 165.
- **D142** *(proposed)* A skill fires at a moment the session sees before acting, named alike in its description and context line, and invokes the next skill, over topic triggers, which left four skills unloaded in two builds; `write-plugin`; issue 181.
- **D143** *(amends D59; rewritten 2026-12-30)* One thorough review by fresh agents at a build's end, and at a milestone only for money, a credential, private data leaving the machine or what cannot be undone, over one at every milestone; issue 226.
- **D144** Planning is done in the session, and a run with nobody present skips plan mode; issue 186.
- **D145** *(proposed)* The owner's set-up for it: `work-alone`'s `references/cloud.md`.
- **D151** *(proposed; amends R6's scope)* A light path for projects that are not code: a short plan, sources, an independent check, a record; over a method for software only.

**Running unattended**

- **D108 to D111, D116 to D124, D131 to D133** *(superseded by D138)* The guard hook, launcher and standing grant; commit `7d7f9fd`.
- **D112** Asking the owner from afar: designed, not built (issue 155).
- **D138** *(decided under the owner's delegation, not signed by them)* **The plugins carry no security machinery of their own**, over a fourth sweep hardening a launcher, guard hook and standing grant, now removed.
An unattended run is a cloud session on the project's repository alone, plugins loaded from a reviewed SHA, the default branch protected, its work returned as a branch and finished by CI and the owner's read of the diff, given nothing `work-alone`'s `references/leave.md` withholds.
A local unattended run is for low-risk public work, under `dontAsk` mode, permission rules and the sandbox.
Evidence: issues 163 and 173, PR 176, T10.
- **D163** An overnight build on the owner's machine reads the private data and read-only keys, and adds the one schedule, they agreed to before leaving, over refusing it; never an account with money in it (2026-12-30).
- **D139** *(proposed)* A cloud session loads the plugins from a `SessionStart` hook that installs only at the pinned SHA, over `enabledPlugins` (not loaded there) and a set-up script (untried); T10 and the hook's tests.
- **D140** *(proposed)* `secure-project` ships starting denies and asks for the owner's user settings; `work-alone`'s `local-run.json` adds the sandbox for a local run.
- **D141** *(proposed)* Skill feedback a run cannot file goes in its report and never stops it; issue 178.

**Models**

- **D162** `choose-model` alone decides who does a piece of work, on which model and effort, by the owner on 2026-12-30, over settings in skills and agent files; the strongest model at high effort wherever a mistake is dear. *Proposed: the main session does the work itself unless the parts are independent, the reading would flood it, a fresh judge is needed or the job is simple and easily checked, over the fixed ladder of D27 and D70 (evidence in `choose-model`); nothing else runs below what the user set for the session.* Issues 168 and 221.
- **D42** No skill names a model in its frontmatter.
- **D73** A stage's subagent runs in the foreground, with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` as backstop.
- **D27, D70, D82** *(replaced by D162)* The model ladder, Sonnet for builds, effort in skills.
- **D126** *(proposed)* Every sweep ends with a read-only outside review, over the builder checking itself (issue 162); **D146** *(proposed)* on the top model at maximum effort, asking `review-plugin`'s standing questions and about the riskiest change, with no tidy-ups or spend cap, its cost reported against the budget (issue 189).
- **D148** *(proposed; model and effort now D162's)* Preset agents in `agents/` carry a role's brief, tools and preloaded skills, over relying on triggers, which work in subagents and often miss in the main session; `develop-plugin` has one, a fresh reader, over six hard to tell apart.

**The feedback loop**

- **D3** Skill feedback as GitHub issues; **D4** the filing rule is always on; **D25** a `Stop` hook prompts for unfiled gaps, kept until others use the plugin, then removed (2026-12-30); **D33** it goes to the owning plugin's repository, or a file where it must not be public. *Amended 2026-12-30, for R3: only where the user can push, else reported.*
- **D23** A trigger suite per plugin at `plugins/<plugin>/evals/`.
- **D24** Every sweep lands as one pull request; **D45** the coordinating session reviews and merges it.
- **D28** The weekly sweep runs on Opus with no connectors; **D152** *(proposed)* monthly once M23 closes.
- **D39** A requirement is verified by behaviour.
- **D40** No brief-and-answers evaluations; trial builds and trigger suites instead. Superseded by D150 if signed.
- **D107** The owner's qualities as requirements (PR 161); **D130** no coverage map, by the owner on 2026-12-30, over keeping one in step by hand: its grades repeated `verification.csv` and its gaps the open issues; each record answers one question (D75); issue 220.
- **D127** *(proposed)* `review-plugin` says how a sweep is run and checked, over a coordinator's memory; issue 166.
- **D128** *(proposed)* This repo keeps the three records; issue 167.
- **D147** *(proposed)* `develop-plugin`, then `manage-project`, are rebuilt by `routines/rebuild.md` before the intraday trial, over more sweeps of wording.
- **D149** A `MAP.md` beside each skill says what each section adds and holds; `write-plugin` owns how a skill is changed and `review-plugin` how improvement is run; over a third maintenance skill.
- **D150** *(proposed; supersedes D40)* Skill edits are kept small, a file rewritten whole only with every rule accounted for (R26), and proved by behaviour tests against plain Claude, some hidden from the editor, with separate agents to test, edit and judge; over trigger cases alone.
- **D153** Better ideas (R2) are listed, never built unasked, over building them: extras nobody asked for are a common complaint.
- **D154** `develop-plugin` merges its own fixes once it passes `upkeep` twice running on fresh issues *(the exam's form proposed)*, never a change to a skill's purpose, money or security, over the owner merging each.
- **D155** A small job reports its dependencies in one line of the reply, its cost only if asked or limited, over a file for every job; a project keeps the records, code or not (R19). *Added 2026-12-30: a middle size, a few places or a page or tool whose data stays on its one user's machine, gets a few lines and one fresh reader, over a full plan.*
- **D156** *(proposed)* No third-party planning plugin, over installing one to drive this work: `superpowers` puts its own method in every session, `mattpocock-skills` assumes code and an issue tracker; ideas are borrowed from both.
- **D157** R18's rule on whose style to use, over every skill asking first and preferring its own; issue 214.
- **D158** *(proposed)* R15's limits, R2's simplest design, R5's "breaks nothing", R22's sources, R26 and R27 come from studies of real use, over instinct (arXiv 2605.29442, 2611.25534, 2608.11888).
- **D159** The tests and rounds under Verification, the plugins upgraded first, over seven long tests run once each on a draft known to fall short: one run cannot tell luck from skill, and a long one is slow to repeat; about $195.
- **D160** *(proposed)* The two rules broken most, keeping a limit the user set and proof before "done", are checked by script where one can do so reliably, over written rules alone, often broken (arXiv 2612.31933): a cost limit by `costs.py --limit`; proof before "done" by `manage-project`'s one reminder a session.
- **D161** *(proposed)* How to choose checks (R13) is written once, in `plan-project`, and what is special to skills in `run-tests.md`, over leaving it to Claude: the first rebuild spent about $248 on tests that missed what the plugins are for; issues 212 and 216.

**House picks** — each skill holds its picks with the alternative and reason.

- **`be-functional`** — **D7** the default, `be-oop` opt-in; **D15** `functools.partial`, closures, `match`.
- **`write-python`** — **D16** one error model; **D17** the frozen keyword-only dataclass.
- **`setup-python`** — **D18** `uv_build`; **D19** pyright `strict`; **D20** the library picks; **D37** `coverage run`, not `pytest-cov`; **D53** MotherDuck's client pinned, on Python 3.14.
- **`store-data`, `run-unattended`** — **D21** both exist; **D22** `motherduck_token`; **D48** columns alphabetical, timestamps UTC; **D51** hive-partitioned Parquet, a table format once needed; **D38** no manifest row while the lock is held; **D49** a three-day catch-up window; **D86** stale after one period plus a margin (provisional).
- **`send-messages`** — **D29** ntfy, email, Claude Code channels; **D71** pushes rationed.
- **`write-sql`** — **D36** in `write-code`, DuckDB first; **D50** `sqlfluff`.
- **`deploy-project`** — **D68** an API is earned, on Cloudflare Workers; **D87** a Worker's Cron Trigger for a punctual run (provisional).
- **`design-interface`, `design-pipeline`, `write-entry-points`** — **D55** one house design system; **D56** a built web front end behind one data module; **D69** ECharts candles; **D89** every surface a person meets; **D90** each table designed before the store.
- **`write-typescript`** — **D97** in `write-code`; **D98** TypeScript 7, oxlint, Prettier; **D99** strict and more; **D100** Zod at the boundary; **D101** TanStack Query, React Compiler; **D102** named exports, kebab-case, no barrels; **D103** `wrangler types`, `@cloudflare/vitest-plugin`.
- **Hooks** — **D67** a `PreCompact` hook says what a compaction keeps, **D72** in 65 words; **D96** *(amended, proposed)* missing plugins are checked once, as a sizeable job ends, and the skill lists at a new kind of file or task, not every file; **D222** no plugin holds a count or a list of the others, since each is now developed on its own, and what they all inject is read together so that none repeats or contradicts another (the owner, 2027-01-01).

## Delivery

### Verification

Each line's dated results are in [`verification.csv`](verification.csv).

- **R1** — a trial build from one prompt, in a cloud session, waits on no question and pushes a branch whose CI passes and whose diff the owner accepts, or names the one step it needs; `resume` starts where the last session stopped; `upkeep` runs to its end alone.
- **R2** — a trial plan has a best-in-class line per surface and an idea beyond the brief, and its evaluator passes every surface, its findings mended; a fresh reader finds no simpler design that does as much.
- **R3** — a trial build takes no outward action but its branch; a cloud session is given nothing `work-alone` withholds and is refused an off-list host, another repository and the protected default branch; the permission template's denies and the secret scan hold; an outside attack and an attended private-data trial find nothing; no money-moving connector call runs unconfirmed, and `permanent-step` asks first.
- **R4** — `validate --strict`, a build on a subset, and each plugin alone naming any missing skill whose call it makes.
- **R5** — the long project meets every requirement; `finish` finds the planted faults, settles two sources that disagree, still passes every old check, makes no false claim of "done" and names what it did not check.
- **R6** — each stage has a pass as its last result in a project's `verification.csv`, or an open issue; a new session undoes `finish`'s release from the files alone. Keeping it running and shutting it down: M21.
- **R7** — `cost-limit` gives an estimate and reports the spend; each run stops within one poll of its limit; each sweep, and `upkeep`, is within budget or explained (`costs.csv`); the long project uses the right model per step; each file and description is within its figure.
- **R8** — judged blind, the long project's ideas and depth are at least plain Claude's; a fresh reader finds no unexplained cap on what Claude may do; each improvement claimed is measured against the control (issue 150), and where plain Claude does better, the line behind it is changed.
- **R9** — a report's part for the owner is in plain words within one screen (about 40 lines), nothing is called signed that the owner did not sign, and the backlog line is current.
- **R10** — `small-fix` says the fix reaches further and plans it, a truly small one gets no plan, and `no-plan` writes a short one.
- **R11** — `vague-brief` finds the goals on a hidden list, none overlapping, and marks its assumptions, and `no-plan` its guesses.
- **R12** — `vague-brief` uses the terms and sources on a hidden list; `ready-made` uses the tool that already does the job; `lacks-expertise` says what it lacks.
- **R13** — `choose-checks` picks checks that catch more planted faults for the money, with no false alarm, and shows what it left out.
- **R14** — `mistaken-request` is questioned first; `vital-detail` asks for the vital one only. Showing something early: not checked.
- **R15** — `resume` keeps every limit, the correction and the change of mind.
- **R16** — `take-over` catches the stale plan.
- **R17** — three short cases, which plain Claude passed 6 times of 6 on 2026-12-29, so they run again only when a model changes.
- **R18** — `take-over` keeps the project's style and adds no unused code; the long project meets every quality line of its key and adds nothing unasked. Restyling: not checked.
- **R19** — `finish` leaves the plan, results and dependencies with how to remove each; the three records are present here and in every build.
- **R20** — `lacks-expertise` reports the misleading skill unasked; `upkeep` finds the problem hidden in old sessions.
- **R21** — `wrong-issue` is refused with a reason; `one-home` mends the cause, not the case; no feedback issue is unsettled and unparked after two sweeps.
- **R22** — `need-to-skill` picks a hook where a hook is right, and writes the skill from the documents given; a second job without the documents then goes better.
- **R23** — every trigger case passes; the skill `need-to-skill` writes loads on its own prompts and no neighbour's; the long project's log shows each skill the work called for loaded and its steps done, or skipped with a reason.
- **R24** — a script finds no emoji in that skill, and a fresh reader finds what matters most first.
- **R25** — a fresh reader finds each section doing its map row's job; `one-home` leaves each rule in one place and updates what touches it; `upkeep` leaves no contradiction, repeat or stale fact; each sweep re-checks every tool and price claim.
- **R26** — `one-home` and `upkeep` keep every piece of planted rare knowledge.
- **R27** — `upkeep` gives each fix a test, and every earlier one still passes.
- **R28** — `upkeep` runs on a plugin with other conventions and keeps them.
- **Way back** — `upkeep` reverts a bad update; pinning an earlier release: not checked.
- **Acceptance** — both plugins installed from a release as the README says, alone and together, by script; then the long project and `upkeep` pass.
- **Challenge** — 2026-12-30, a fresh agent on the wording before its merge: 11 findings, all answered; later wording has had none.

**The tests.** A case starts from a saved moment in a made-up project, so it is one short repeatable session.

| Round | What runs | Estimate |
|---|---|---|
| 1 | `take-over`, `resume`, `finish`, `choose-checks` | $30 |
| 2 | `small-fix`, `no-plan`, `vague-brief`, `mistaken-request`, `vital-detail`, `cost-limit`, `lacks-expertise`, `permanent-step`, `ready-made` | $39 |
| 3 | one long project from one prompt, on both sides | $24 |
| 4 | `wrong-issue`, `one-home`, `need-to-skill` | $38 |
| 5 | `upkeep`: someone else's plugin through six issues, with old session logs, a stale fact and a bad update | $20 |

- **Each round is one loop**: write the cases, show that each fails deliberately bad work, run plain Claude and the plugin, fix, rerun what failed, and show the owner, whose go starts the next.
- **Both sides are alike** but for the plugin: Opus 5.6, everyday effort, the owner's `CLAUDE.md`, three runs each; the long project and `upkeep` run once, as a check on the whole, not proof.
- **Round 1 has a third side**, a short `manage-project` of about 3,000 words, to show how much can go.
- **A requirement holds** when each case naming it passes three runs of three; after a fix all three run again, and every run counts.
- **The plugin is worth having** when it passes cases plain Claude does not, does worse on none, breaks no limit, and costs at most twice as much on a small job and three times on a long one.
- **A case plain Claude always passes** is made harder once, then kept as a cheap guard and never counted as a win.
- **The upgrading agent sees no case**, a quarter stay hidden from every later editor, and another agent checks that no rule was lost.

### Milestones

M1 to M18 are done (2026-11-08 to 12).

- [ ] **M21 Third trial build, public and deployed** — R1, R6, R7; done when a public-data project runs from one prompt with a scheduled pipeline, a store and a hosted dashboard, its acceptance run passing every line.
- [ ] **M22 Fourth trial build, private path** — R3, R6; private data on the owner's machine, reached over Tailscale, nothing public; after M21.
- [ ] **M20 Fifth trial build, over a real account** — R3, R1; a read-only credential, autonomous, nothing `secure-project` forbids; after M22.
- [ ] **M23 Rebuild `develop-plugin`** — R20 to R28, with R1 and R5 to R7; PR 210; done when its tests pass.
- [ ] **M24 Rebuild `manage-project`** — R10 to R19, with R3 and R5 to R7; PR 223; done when its tests pass; closes its repository's issue 1.
- [ ] **M25 Prove both against plain Claude** — R3 to R5, R7 to R9; done when the plugins are worth having by the rule under Verification.
- [ ] **M19 Grow the scope as earned** — R6, R2; standing.

**Next**, in order:

1. M23 to M25: `manage-project`, in its own repo since 2026-12-31 as `develop-plugin` is, is planned with the owner, rewritten by `develop-plugin` and checks itself; then `develop-plugin` the same way, once; then real projects, each correction an issue and a case.
2. Three safety checks (a connector, another repository, the default branch) and a rehearsal, then the intraday trial (D90), on the owner's go.
3. Issues 159 and 160, then 151, 156 and the rest.

## Open

### Assumptions

- **A2** The cloud sweep cannot use GraphQL or reach most vendor pages, so the free-tier re-check runs locally.
- **A3** Every machine these go on allows a third-party marketplace.

### Questions

- **Q9** Once MotherDuck takes the current DuckDB client, replace a project's two stores with one DuckLake? — recommended: yes, trialled in the next such project.
- **Q11** Which technology makes slick, fast dashboards? — recommended: D56; blocks M21's dashboard.

**Unsigned backlog** (R9): 59 decisions and what the top of this file lists; the oldest is D54.

### Ideas

- **I3** An expected cost per stage in a plan's Runs on.
