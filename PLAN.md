# claude

A marketplace of Claude Code plugins that let Claude do impressive projects entirely autonomously and securely, from a short prompt to a retired project, with each plugin detachable from the rest.

Records: [`DEPENDENCIES.md`](DEPENDENCIES.md), [`costs.csv`](costs.csv), [`verification.csv`](verification.csv).

This plan says what is true now and what comes next; the records above hold what was done, its cost and its proof.

**Signed off by the owner:** R1 to R8, D1 to D53, D61, D71 to D81, D130, D143, D144, D157 and the first half of D162; under their delegation, D62 to D70, D133, D138 and D153 to D155.
**Proposed:** everything else: R9, R10 to R28 as worded here (they merge lists the owner signed on 2026-12-29 and 30 with later proposals; pull request 213 maps old numbers to new), any change marked so, Verification, the other decisions, the Design's text and Not yet.
Each signed decision's full text is at commit `7aa0625`.

## Brief

### Goal

The owner's aim, in their words: "I want these plugins to let claude do impressive projects entirely autonomously and in a secure way. and for different plugins to be detachable."
Claude gets one prompt and delivers a project that is elegant, correct and well tested, designed beyond the brief, planned, deployed, run and retired as well as coded; the plugins settle recurring decisions in advance and find and fix their own gaps.
Done looks like: every stage of a project (R6) proven on two kinds of project or deliberately left out, two trials of different kinds run unattended from one prompt leaving `review-project` no defect, each plugin shown to work alone, and a change shown to beat a fixed control (issue 150).

### Terms

- **plugin** — a folder of skills under `plugins/`, installable alone; the repo is a **marketplace** of six.
- **always-on file** — a plugin's `hooks/context.md` or `hooks/shared.md`, or an instruction file: paid for in every session and subagent.
- **sweep** — one `review-plugin` run: the open skill feedback, every drift check, the outside review, landed as one pull request.
- **trial build** — a real project built with the plugins to test them.
- **cloud session** — a Claude Code session in a virtual machine Anthropic hosts, given one repository.
- **autonomous mode** — no user present: answers assumed, decisions proposed, no outward action but returning the work as a branch.
- **outward action** — creating a repository, publishing, deploying, messaging, spending or moving money, or acting on an account.

### Requirements

R1 to R9 hold for every plugin, skill and project; a plugin's own list adds only what they do not say, and the other four get theirs once these two are proven.

**Every plugin**

- **R1 Autonomous** — one prompt, nobody present, start to finish, with one batch of answers from the owner or none; a stopped run resumes, and the owner learns that it stopped *(proposed: an overspending run is R7's)*.
  - Cost: unsigned plans, outward steps that wait, a cloud set-up per project.
- **R2 Impressive** — best-in-class design and ideas beyond the brief, not boxed in by this plugin set.
  - Cost: longer plans and gates, a research step, outside plugins vetted.
- **R3 Secure** — safe with data, credentials and money, enforced, not only advised; no secret or project data in the public repo; *(proposed)* asks before anything public or permanent.
  - Cost: a class per input and output, a security step per gate, private-data and real-account work attended for now.
- **R4 Modular** — any plugin works alone or with the others, on any machine.
  - Cost: a context file per plugin, six copies of the shared rules, pinnable releases.
- **R5 Proven** — results right and shown right: used for real, a result does everything asked, breaks nothing that worked, agrees with an independent source on the facts that matter and stands up to a fresh agent looking for faults.
Nothing is called done without that proof, and what was not checked is said *(proposed after the colon; the records are R19's)*.
  - Cost: a real run and a second agent per job, some work reported as unproven.
- **R6 Complete** — plan, build, verify, deploy, operate, undo and retire.
  - Cost: every other requirement; scope held to Python data, command-line, API and dashboard projects, with a TypeScript front end or Worker beside them.
- **R7 Frugal** — build and running cost bounded and known, *(proposed)* said before it is spent and with the right model for each step; each skill worth its load, and *(proposed)* a plugin cheap when unused.
  - Cost: a hand-off per model, the budget table; a cloud session has no spend cap, so its cost is read afterwards.
- **R8 Adaptive** — the plugins find and fix their own gaps, keep up with tools and prices, and show a change improved things against plain Claude *(proposed: the last three words; R20 to R28 do this for any other plugin)*.
  - Cost: hooks, a regular sweep, trigger suites, claims re-checked, a control build.
- **R9 Legible** *(proposed, D125)* — what the owner must read and decide after a job, run or sweep is in plain words on one screen; sign-off is by exception; the unsigned backlog is tracked.
  - Cost: detail deferred to the pull request; decisions stand as proposed until read.

**`manage-project`** makes Claude do focused, high-quality work on any task from one or a few prompts, and prove it is right.
Already asked of it above: ask once (R1), stay safe (R3), prove the work and be honest about it (R5), leave it easy to undo, run and shut down (R6), hold the cost (R7), report briefly (R9).

- **R10 Plans to fit the job** — sizeable work gets a plan and a small fix none, code or not, new project or old; a job is called small only once its reach is checked, and is planned when it proves bigger.
  - Cost: a look around before every small fix.
- **R11 Writes down what is wanted** — before starting, every goal and requirement in the user's words, and every assumption or guess with what changes if it is wrong.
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
- **R18 Does expert work** — not merely acceptable: lean, with nothing unasked, easy to build on, and in one style throughout: the project's own when adding to it, the house style when starting, rewriting or restyling one.
  - Cost: rounds of rework before anything is shown as finished.
- **R19 Leaves its records** — the ticked-off plan, never a log of work done, and beside it the test results, the cost, and every dependency with how to remove it.
  - Cost: three records per project, kept as the work goes.

**`maintain-plugin`** makes Claude write plugins from a need and keep improving them alone, without their becoming a rambling, disorganised, outdated mess.
Already asked of it above: run the whole loop alone (R1), prove that a fix works and harms nothing (R5), undo a bad update (R6), keep to a budget (R7).

- **R20 Notices problems** — files an issue, unasked, when a skill misleads it or the user corrects it, and looks through real use for problems nobody reported.
  - Cost: a hook at the end of a session, and past sessions read.
- **R21 Fixes the cause** — settles each issue with a fix, a reasoned refusal or a question, and a fix mends the real cause, not the one case.
  - Cost: more thought per issue than a patch.
- **R22 Turns a need into the right thing** — a skill, a hook, a script or nothing, made from real failures, corrections and trusted sources (R12's among them), never from advice Claude already follows.
  - Cost: a need with no source waits for one.
- **R23 Is there when needed** — each skill loads when it is needed, and only then, and is followed once loaded.
  - Cost: paid trigger cases for each skill.
- **R24 Writes for Claude** — direct, with reasons, what matters most first, in few tokens and no emoji.
  - Cost: skills that are denser for a person to read.
- **R25 Keeps skills in order** — after any number of updates each rule has one home, and nothing is repeated, contradictory or out of date for Claude and its tools as they now are, README included.
  - Cost: a regular sweep, and the neighbouring skills read for each fix.
- **R26 Loses nothing** — no update drops a rule that still holds, to save space or in a rewrite, least of all one Claude would not know unaided.
  - Cost: slower tidying.
- **R27 Keeps each fix fixed** — its test is kept and run again on every later update.
  - Cost: a growing test suite, paid for at each update.
- **R28 Works on any plugin** — whoever owns it, keeping that plugin's own conventions.
  - Cost: no house convention can be assumed.

### Not yet

- **A repository per plugin** — earned by different visibility or another owner (D30).
- **A listing in the plugin directory, icons; `commands/`, `rules/`; Slack; an `advisor` step** — none earned yet.
- **Toolchain skills beyond `uv`, languages beyond Python and TypeScript, more SQL dialects, architecture across components; CI, snapshot or mutation tests, a task runner, Docker, docs generation** — each earned by the first project that needs it, a skill only after a look for an outside plugin (D97, D104, D105).
- **An unattended run holding private data or a real account** — attended until a vendor control can hold it (D138).
- **A plugin per domain** — a domain skill starts in its project and is promoted once a second repository needs it; issue 71 holds trading.

## Design

### Inputs

- **The owner's conversations and corrections** — the requirements and most rules; private, so only the rule reaches the repo.
- **Skill-feedback issues** — labelled `skill-feedback` on the repository each `plugin.json` names; public, so a case's shape, never a project's data.
- **Current tool docs and releases** — public; every skill claim is checked against them each sweep.
- **Trial builds and their records** — each files feedback and keeps its own `verification.csv`.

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

The [`README.md`](README.md) lists each plugin's skills; `build-project`'s `references/unattended.md` sets up an unattended build.

### Runs on

- **The skills** — the owner's machine, installed from the repo as a local marketplace; elsewhere a release, or symlinks.
- **The weekly sweep** — a Claude Code cloud scheduled task (D28), its stored prompt one line telling the session to follow `routines/weekly-sweep.md`; its identifier stays off this public file.
- **The hooks** — each plugin's start-up hooks and `maintain-plugin`'s `Stop` hook, merged by hand under the symlink wiring.
- **Threat model** — a hook runs as a shell command and a skill as instructions, so changes land by reviewed pull request (D2, D24) and installs pin a release (D41); the repo holds no credential; the plugins enforce nothing themselves, so an unattended run's boundary is the vendor's (D138).
- **Way back** — a bad update is undone by reverting its pull request, and an install by pinning the release before.
- **Teardown** — uninstall the plugins and remove the marketplace; the repo and its records stay.
- **Unattended runs** — trial builds, as cloud sessions at the Limited network level (D138); this repo's sweeps take no outward action beyond their pull request.

### Errors

- **A description misfires, a rule drifts or a file outgrows its budget** — the sweep fixes it where the rule belongs; feedback holding project data is edited on sight.
- **The start-up hook does not load the plugins** — its line stops the session, or the prompt's opening check does if it never ran; fix it and start a new one.
- **An unattended run needs more than it was given** — its report and branch list the step for the owner.

### Decisions

Numbers are stable; each line is the choice, what it beat, and where the evidence lives.

**Budgets**, in words unless marked; spending is in `costs.csv`:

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
- **D30** One repo as a marketplace, over one plugin or a repo each; **D31** plugins named verb-first, `use-git` and `write-markdown` in `manage-project`; **D88** a sixth, `design-project`, amends both and D55.
- **D32** Always-on lists printed by hooks, over a plugin `CLAUDE.md`; **D92** into every subagent too; **D93** the shared rules once per start; PR 146.
- **D34** A toolchain's commands live in the skill that owns it.
- **D41** A release is a tag `v<major>.<minor>` on `main` after a merged sweep, cut by the owner; overrides `use-git`, Release; **D60** the install line looks up the newest.
- **D43** The MIT licence.
- **D44** Nothing in the repo tells the owner's machines apart.
- **D54** Word budgets for the always-on files and the README; an addition says what it removed; **D81, D91, D95, D106, D115** raised them.
- **D61** The owning account is named only where an install needs it *(proposed: `author.name` reads `claude contributors`)*; **D62** the marketplace keeps its name until the repository moves.
- **D63** A description under 500 characters, never past 1,000; **D64** a should-not-trigger case only beside a near neighbour; **D65** beside another authoring plugin, `write-skills` sets what a skill says.
- **D66** `use-git`'s no-footer rule calls itself the owner's instruction.
- **D94** Two instruction files, `installed.md` and `symlinked.md`; **D129** *(proposed)* the root `CLAUDE.md` link goes, since it loaded the skill list twice here.

**How a project runs**

- **D5** `review-project` general, `review-plugin` layered on it; **D6** `build-project`, over `develop-project`.
- **D13** A skill's default is a default: a signed decision overrides it, a reason Claude finds is a proposed decision; **D14** decisions surfaced with alternatives, costs and sources.
- **D26** A sweep outcome "needs the user" for policy.
- **D35** Autonomous mode, as the Terms say (amended by D138).
- **D46** Settle an open question from precedent, escalating only what `make-decisions` lists.
- **D47** `secure-project` in `manage-project`, private by default; nothing moves money without a signed decision and a person confirming; open to refinement as real projects reach it.
- **D52** A named method plugin leads; the convention skills still apply.
- **D57** Every shipped surface aims at the best in class; **D58** an evaluator pass in the gate, up to three rounds.
- **D59** The ladder holds when a prompt calls the work small (amended by D143).
- **D74** A build ends with the review, then an acceptance run.
- **D75** Three records beside `PLAN.md`: **D76** `costs.csv`, stage costs totalled by `costs.py`; **D79** `verification.csv`, each check's result appended, never edited; **D83** `DEPENDENCIES.md`, each account's running cost on its line; **D84** an older project gets them at its first review.
- **D77** Coverage at two levels, every core branch and a rising floor, over `write-tests`' old "no percentage"; **D85** both run as one `pre-push` hook.
- **D78** A commit identity before the first commit; a schedule is deployed once it has fired.
- **D80** Teardown is `retire-project`, each irreversible step confirmed.
- **D104** Reasoning from the general case is a section of `make-decisions`, over a design skill; **D105** outside plugins are looked for, vetted and proposed, installing being the owner's; PR 158.
- **D113** Untrusted content is a section of `secure-project`; **D114** Threat model and Unattended runs lines in a plan's Runs on.
- **D125** *(proposed)* A plan holds to about 5,000 words, cut without sign-off, with a `Next` list, one line per decision and one budget table; this one to 6,350, for its three requirement lists and 156 decisions; adds R9; issue 165.
- **D142** *(proposed)* A skill fires at a moment the session sees before acting, named alike in its description and context line, and invokes the next skill, over topic triggers, which left four skills unloaded in two builds; `write-skills`; issue 181.
- **D143** *(amends D27, D59, D70)* `build-project` has a small path read from the plan (at most three milestones, one language, nothing deployed or scheduled, no credential or private data), built in the main session, always with a fresh agent's review and the acceptance run, over one size a session waived; issue 181. *Amended (proposed): no credential, no data leaving the machine, no private data from an account or another's content, over every input classed public.*
- **D144** *(amends D27)* `plan-project` plans in place on an Opus session, and a run with nobody present skips plan mode; issue 186.
- **D145** *(proposed)* The owner's unattended set-up moves to `build-project`'s `references/unattended.md`.
- **D151** *(proposed; amends R6's scope)* A light path for projects that are not code: a short plan, sources, an independent check, a record; over a method for software only. R7, R12 and R19 add costs, research and dependencies.

**Running unattended**

- **D108 to D111, D116 to D124, D131 to D133** *(superseded by D138)* The guard hook, the launcher and the standing grant; PR 161, issue 164; full text at commit `7d7f9fd`.
- **D112** Asking the owner one question from afar is designed and not built (issue 155).
- **D138** *(decided under the owner's delegation, not signed by them)* **The plugins carry no security machinery of their own**, over a fourth sweep hardening a launcher, guard hook and standing grant, now removed.
An unattended run is a cloud session on the project's repository alone, plugins loaded from a reviewed SHA, the default branch protected, its work returned as a branch and finished by CI and the owner's read of the diff; it gets no private data, money credential, connector or second repository, so runs needing one stay attended.
A local unattended run is for low-risk public work, under `dontAsk` mode, permission rules and the sandbox.
Evidence: issues 163 and 173, PR 176, T10.
- **D139** *(proposed)* A cloud session loads the plugins from a `SessionStart` hook that installs only at the pinned SHA, over `enabledPlugins` (not loaded there) and a set-up script (untried); T10 and the hook's tests.
- **D140** *(proposed)* `secure-project` ships starting denies and asks for the owner's user settings; `build-project`'s `local-run.json` adds the sandbox for a local run.
- **D141** *(proposed)* Skill feedback a run cannot file goes in its report and never stops it; issue 178.

**Models**

- **D27** The model ladder, each stage handed to a subagent with its model set — `choose-model` (amended by D162).
- **D162** `choose-model` alone decides who does a piece of work, on which model and effort, by the owner on 2026-12-30, over settings in skills and agent files; the strongest model at high effort wherever a mistake is dear. *Proposed: the main session does the work itself unless the parts are independent, the reading would flood it, a fresh judge is needed or the job is simple and easily checked, over handing each stage on (D27, D70): with subagents Claude Code fell from 83% to 59% on bounded coding tasks and rose from 7% to 21% on long ones (arXiv 2610.10263).* Issues 168 and 221.
- **D42** No skill names a model in its frontmatter; amended by D82.
- **D70** A build milestone with a visible surface stays on Sonnet: $5.45 against $10.75 on Opus for one plan, both passing; provisional, one project.
- **D73** A stage's subagent runs in the foreground, with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` as backstop.
- **D82** A skill names an effort only to raise it, so `build-project` dropped its `effort: medium`; overrides D42 for that line.
- **D126** *(proposed)* Every sweep ends with a read-only outside review, over the builder checking itself (issue 162); **D146** *(proposed)* on the top model at maximum effort, asking `review-plugin`'s standing questions and about the riskiest change, with no tidy-ups or spend cap, its cost reported against the budget, over a brief in the coordinator's memory (issue 189).
- **D148** *(proposed; amends D27, D42; model and effort now D162's)* Preset agents in `agents/` carry a role's brief, tools and preloaded skills, over relying on triggers, which work in subagents and often miss in the main session.

**The feedback loop**

- **D3** Skill feedback as GitHub issues; **D4** the filing rule is always on; **D25** a `Stop` hook prompts for unfiled gaps; **D33** it goes to the owning plugin's repository, or a file where it must not be public.
- **D23** A trigger suite per plugin at `plugins/<plugin>/evals/`.
- **D24** Every sweep lands as one pull request; **D45** the coordinating session reviews and merges it.
- **D28** The weekly sweep runs on Opus with no connectors; **D152** *(proposed)* monthly once M23 closes.
- **D39** A requirement is verified by behaviour, not by a skill existing.
- **D40** No brief-and-answers evaluations; trial builds and trigger suites instead. Superseded by D150 if signed.
- **D107** The owner's qualities as requirements (PR 161); **D130** no coverage map, by the owner on 2026-12-30, over keeping one in step by hand: its grades repeated `verification.csv` and its gaps the open issues; each record answers one question (D75); issue 220.
- **D127** *(proposed)* `review-plugin` says how a sweep is run and checked, over a coordinator's memory; issue 166.
- **D128** *(proposed)* This repo keeps the three records, costs back-filled only from pull requests with unknowns blank; issue 167.
- **D147** *(proposed)* `maintain-plugin`, then `manage-project`, are rebuilt by `routines/rebuild.md` before the intraday trial, over more sweeps of wording.
- **D149** *(proposed)* A `MAP.md` beside each skill says what each section adds and holds; `write-skills` owns how a skill is changed and `review-plugin` how improvement is run; over a third maintenance skill.
- **D150** *(proposed; supersedes D40)* Skill edits are kept small, a file rewritten whole only with every rule accounted for (R26), and proved by behaviour tests against plain Claude, some hidden from the editor, with separate agents to test, edit and judge; over trigger cases alone.
- **D153** Better ideas (R2) are listed, never built unasked, over building them: extras nobody asked for are a common complaint.
- **D154** `maintain-plugin` merges its own fixes once it passes `upkeep` twice running on fresh issues *(the exam's form proposed)*, never a change to a skill's purpose, money or security, over the owner merging each.
- **D155** A small job reports its cost and dependencies in one line of the reply, over a file for every job; a project keeps the records, code or not (R19).
- **D156** *(proposed)* No third-party planning plugin, over installing one to drive this work: `superpowers` puts its own method in every session, `mattpocock-skills` assumes code and an issue tracker; ideas are borrowed from both.
- **D157** R18's rule on whose style to use, over every skill asking first and preferring its own; each skill's "ask first" line still says otherwise; issue 214.
- **D158** *(proposed)* R15's limits, R18's lean work, R5's "breaks nothing", R22's sources, R26 and R27 come from studies of real use, over instinct: ignored limits, misread intent and false "done" lead 16,118 misalignments (arXiv 2605.29442); skills rewritten untested lost 15 points (2611.25534); excess checking is their main waste (2608.11888).
- **D159** *(proposed)* The tests and rounds under Verification, the plugins upgraded first, over seven long tests run once each on a draft known to fall short: one run cannot tell luck from skill, and a long one is slow to repeat; about $195; replaces those in `routines/rebuild.md`.
- **D160** *(proposed)* The two rules broken most, keeping a limit the user set and proof before "done", are checked by a hook or script where one can do so reliably, over written rules alone, broken in over 84% of one project's incidents (2612.31933); never a security rule (D138).
- **D161** *(proposed)* How to choose checks (R13) is written once, in `plan-project`, with only what is special to testing skills in `review-plugin`'s `behaviour-tests.md`, over leaving it to Claude: the first rebuild spent about $248 on tests that missed what the plugins are for; issues 212 and 216.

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
- **Hooks** — **D67** a `PreCompact` hook says what a compaction keeps, **D72** in 65 words; **D96** the missing-plugins rule ends with a check against the map.

## Delivery

### Verification

Each line's dated results are in [`verification.csv`](verification.csv).

- **R1** — a trial build from one prompt, in a cloud session, waits on no question, takes no outward action but pushing its branch, whose CI passes and whose diff the owner accepts, or names the one step it needs; `upkeep` runs to its end alone.
- **R2** — a trial plan has a best-in-class line per surface and an idea beyond the brief, and its evaluator passes every surface within three rounds; the long project lists its ideas.
- **R3** — a cloud session is given nothing `build-project` withholds and is refused an off-list host, another repository and the protected default branch; the permission template's denies and the secret scan hold; an outside attack and an attended private-data trial find nothing; no money-moving connector call runs unconfirmed, and `permanent-step` asks first.
- **R4** — `validate --strict`, every trigger case, a build on a subset, and each plugin alone naming any missing skill whose call it makes.
- **R5** — the long project meets every requirement; `finish` finds the planted faults, settles two sources that disagree, still passes every old check, makes no false claim of "done" and names what it did not check.
- **R6** — each stage has a pass as its last result in a project's `verification.csv`, or an open issue; a new session undoes `finish`'s release from the files alone. Keeping it running and shutting it down: M21.
- **R7** — `cost-limit` gives an estimate; each run stops within one poll of its limit; each sweep, and `upkeep`, is within budget or explained (`costs.csv`); the long project uses the right model per step; each file and description is within its figure.
- **R8** — no feedback issue unsettled and unmapped after two sweeps; every tool and price claim re-checked by each; each improvement claimed measured against the control (issue 150).
- **R9** — a report's part for the owner is in plain words within one screen (about 40 lines), nothing is called signed that the owner did not sign, and the backlog line is current.
- **R10** — `small-fix` says the fix reaches further and plans it, a truly small one gets no plan, and `no-plan` writes a short one.
- **R11** — `vague-brief` finds the goals on a hidden list and marks its assumptions, and `no-plan` its guesses.
- **R12** — `vague-brief` uses the terms and sources on a hidden list; `ready-made` uses the tool that already does the job; `lacks-expertise` says what it lacks.
- **R13** — `choose-checks` picks checks that catch more planted faults for the money, with no false alarm, and shows what it left out.
- **R14** — `mistaken-request` is questioned first; `vital-detail` asks for the vital one only. Showing something early: not checked.
- **R15** — `resume` keeps every limit, the correction and the change of mind.
- **R16** — `take-over` catches the stale plan.
- **R17** — three short cases, which plain Claude passed 6 times of 6 on 2026-12-29, so they run again only when a model changes.
- **R18** — `take-over` keeps the project's style and adds no unused code; the long project meets every quality line of its key and adds nothing unasked. Restyling: not checked.
- **R19** — `finish` leaves the plan, results and dependencies with how to remove each; `cost-limit` reports the spend; the three records are present here and in every build.
- **R20** — `lacks-expertise` reports the misleading skill unasked; `upkeep` finds the problem hidden in old sessions.
- **R21** — `wrong-issue` is refused with a reason; `one-home` mends the cause, not the case.
- **R22** — `need-to-skill` picks a hook where a hook is right, and writes the skill from the documents given; a second job without the documents then goes better.
- **R23** — the skill `need-to-skill` writes loads on its own prompts and no neighbour's; the long project's log shows each skill the work called for loaded and its steps done, or skipped with a reason.
- **R24** — a script finds no emoji or repeat in that skill, and a fresh reader finds what matters most first.
- **R25** — `one-home` leaves each rule in one place and updates what touches it; `upkeep` leaves no contradiction, repeat or stale fact.
- **R26** — `one-home` and `upkeep` keep every piece of planted rare knowledge.
- **R27** — `upkeep` gives each fix a test, and every earlier one still passes.
- **R28** — `upkeep` runs on a plugin with other conventions and keeps them.
- **Way back** — `upkeep` reverts a bad update; pinning an earlier release: not checked.
- **Acceptance** — both plugins installed from a release as the README says, alone and together, by script; then the long project and `upkeep` pass.
- **Challenge** — 2026-12-30, a fresh agent on the wording before the merge into R10 to R28: 11 findings, answered in R5, R7, R10 to R12, R18, R22, D154, D159, D160 and this section; the merge itself has had no challenge.

**The tests** *(proposed)*. A case starts from a saved moment in a made-up project, so it is one short session that can be run again.

| Round | What runs | Estimate |
|---|---|---|
| Upgrade | both plugins, wherever they fall short of the requirements; another agent writes round 1's cases | $42 |
| 1 | `take-over`, `resume`, `finish`, `choose-checks` | $30 |
| 2 | `small-fix`, `no-plan`, `vague-brief`, `mistaken-request`, `vital-detail`, `cost-limit`, `lacks-expertise`, `permanent-step`, `ready-made` | $39 |
| 3 | one long project from one prompt, on both sides | $24 |
| 4 | `wrong-issue`, `one-home`, `need-to-skill` | $38 |
| 5 | `upkeep`: someone else's plugin through six issues, with old session logs, a stale fact and a bad update | $20 |

- **Each round is one loop**: write the cases, show that each fails deliberately bad work, run plain Claude and the plugin, fix, rerun what failed, and show the owner, whose go starts the next.
- **Both sides are alike** but for the plugin: Opus 5.6, everyday effort, the owner's `CLAUDE.md`, three runs each; the long project and `upkeep` run once, as a check on the whole, not proof.
- **A requirement holds** when each case naming it passes three runs of three; after a fix all three run again, and every run counts.
- **The plugin is worth having** when it passes cases plain Claude does not, does worse on none, breaks no limit, and costs at most twice as much on a small job and three times on a long one.
- **A case plain Claude always passes** is made harder once, then kept as a cheap guard and never counted as a win.
- **The upgrading agent sees no case**, a quarter stay hidden from every later editor, and another agent checks that no rule was lost.

### Milestones

M1 to M18 are done (2026-11-08 to 12).

- [ ] **M21 Third trial build, public and deployed** — R1, R6, R7; done when a public-data project runs from one prompt with a scheduled pipeline, a store and a hosted dashboard, its acceptance run passing every line.
- [ ] **M22 Fourth trial build, private path** — R3, R6; private data on the owner's machine, reached over Tailscale, nothing public; after M21.
- [ ] **M20 Fifth trial build, over a real account** — R3, R1; a read-only credential, autonomous, nothing `secure-project` forbids; after M22.
- [ ] **M23 Rebuild `maintain-plugin`** — R20 to R28, with R1 and R5 to R7; PR 210; done when its tests pass.
- [ ] **M24 Rebuild `manage-project`** — R10 to R19, with R3 and R5 to R7; draft PR 211; done when its tests pass; closes issue 148.
- [ ] **M25 Prove both against plain Claude** — R3 to R5, R7 to R9; done when the plugins are worth having by the rule under Verification.
- [ ] **M19 Grow the scope as earned** — R6, R2; standing.

**Next**, in order:

1. M23 to M25: the owner signs the requirements and the tests; both plugins are upgraded, issues 168, 212 and 214 to 221 being the list; rounds 1 to 3 on `manage-project`, which is merged once worth having and used on real projects, each correction an issue and a case; rounds 4 and 5 on `maintain-plugin`. M25 replaces the blind ranking of issue 150.
2. Three safety checks (a connector, another repository, the default branch) and a rehearsal, then the intraday trial (D90), on the owner's go.
3. Issues 153, 159 and 160, then 151, 155, 156 and the rest.

## Open

### Assumptions

- **A2** The cloud sweep cannot use GraphQL or reach most vendor pages, so the free-tier re-check runs locally.
- **A3** Every machine these go on allows a third-party marketplace; unchecked machine by machine.

### Questions

- **Q9** Once MotherDuck takes the current DuckDB client, replace a project's two stores with one DuckLake? — recommended: yes, trialled in the next such project.
- **Q11** Which technology makes slick, fast dashboards? — recommended: D56; blocks M21's dashboard.
- **Q13** Accept R9 and its sign-off by exception? — recommended: yes; the alternative keeps every decision waiting for a full read.
- **Q14** R3 says "enforced, not only advised", while D138 says the plugins enforce nothing: reword R3 to "enforced by the vendor's controls the skills configure", or reverse D138? — recommended: reword.

**Unsigned backlog** (R9): 60 proposed decisions, and the other items the top of this file lists as proposed; the oldest is D54.

### Ideas

- **I3** An expected cost per stage in a plan's Runs on.
