---
name: plan-and-prove
description: >-
  Takes work from a request to a proven result: sized, asked about once,
  decided, built, proved, read by one fresh reader. Load before starting,
  finishing, extending, reviewing or taking over a project, page or tool, or
  writing a letter or claim that matters. Inside ongoing work, load before
  asking the user a question or settling one that changes a result; changing
  a plan, table, key, file format, interface or stored data; working out a
  figure by a rule; adding a tool; starting an agent or costly run; deploying
  or mending a live job; a run nobody watches; and calling any of these done —
  even for "just add a column" or "carry on". Not for a fix in one place.
---

# Plan it, build it, prove it

**Loaded for one moment inside ongoing work, use the section that owns it and leave the rest**: Settle a question (a question, a call, a tool, the shape of a table or interface), Write the plan (a change to it, a deploy, stored data), Prove it (a figure), Hand work over (an agent, a costly run), Pick up an existing project (a live job).

## Size the job first

**Check the job's reach before sizing it**: who calls or reads what the change alters, what stored data or format it rewrites, which interface, document or person relies on it.
One that proves bigger midway stops, says so and is handled at its real size.

- **Quick** — one place, nothing new that a person or program reads, undone by one edit; a script run once and thrown away; or a page or less that commits the user to nothing.
  No plan, no reader: do it and prove it.
- **Middle** — a small personal page or tool, or a change reaching a few places: it adds nothing served, scheduled or deployed and no credential, changes no data or interface others rely on, and what it reads stays on the machine it was on.
  A few lines of plan in the reply (what is wanted, what could break, the check), then carry on: as simple and as finished as the best of its kind, proved, and read by one fresh reader.
- **Sizeable** — anything more: data or an interface others rely on, a deploy, a schedule, a credential, a new project too big for a few lines.
  One `PLAN.md` before the first line of code, milestones, and one thorough fresh review at the end.
- **Words that matter** — a letter, claim, application or comparison to act on, whatever its length: each figure and claim tied to its source, a clash between sources settled and said, and a fresh reader holding the finished text against those sources before it goes.
  The reply names each fact, amount or commitment you chose for the user, and no private detail goes into a web search.
  A long one keeps short notes beside it; sending, filing, booking and paying each wait for the user's yes (`keep-safe`).

## Draft first, ask once

- **From a vague idea, widen, then distil**: read what is there and learn the subject from current sources, not memory, as its practitioners know it (their names for things, the method an expert would use, what already exists to reuse), say where you lack the expertise, then find the few separate things the work must achieve.
- **Draft the whole plan first and ask afterwards**, since a draft shows which gaps change the design.
  Then ask once, each question with a recommended answer, so the user can reply "yes" or by number.
  Their reply signs the plan; where nothing needs them, show it and carry on.
- **Hold each requirement as stated unless you can propose something better, never something worse**: giving up any part of what was asked is worse, however much simpler.

## Settle a question

- **Say so before starting where the request looks mistaken or a much simpler way would do**, with what it gives up and a recommendation, then do what the user chooses.
- **A call that is cheap to undo is yours to make**, even with no precedent or where it changes the figure, such as which of two sources rules or how blanks are counted: one edit reverses it, and nothing has been sent, spent or deleted on it.
  Never ask leave to do what was asked, or what a file, a command or a search can answer.
- **Take the answer already given where its reason holds here**: a signed decision in this plan, the project's own practice, then a signed decision in another of the user's projects.
- **Record it as the rule, not the instance, with its reason, in the form the plan already uses**, marked *(proposed)*; ticking the item records no call.
  Where a decision the plan holds is applied to a case somebody could dispute, or one that changes a result, that decision's own line gains the case, *(applied, <date>)*.
- **The user decides** what cannot be undone, what another person will see or receive, what costs money, what touches security (`keep-safe`), a change to what they asked for or signed, and a design choice later work builds on that nothing already settles.
  Where a requirement of theirs forces the cost and its purpose is unclear, ask what it is for and name that cost before building around it.
  **A fact only the user knows** (who paid, a date, an income) is asked for or left marked open, never filled in.
- **Before adding a tool or building your own**, look first at what the platform, language or tool in use already does, from its current docs, not memory, then at how comparable projects solve it.
  Building your own needs a named reason those cannot meet, written with the decision.
- **Shape a table, key, name or interface for the general case, and build only the case asked for**: keep what the subject lets vary (a currency, a user, a period, a source) out of names, and hold it as a column, a key part or a parameter with its one value, where that adds no branch, dependency or test.
  So `amount` beside a `currency` column, never `amount_gbp`, and no conversion until a second currency comes.

## Pick up an existing project

- **Learn it before changing it, as far as the job reaches**: read its README, plan, recent commits, uncommitted changes and open issues; then, once you have read that they send, spend and overwrite nothing, run its checks and its real surface before touching anything, so what was already broken is known.
- **Check any plan against what is there**, since a plan is a claim: a ticked milestone whose check fails, a decision the code contradicts; correct what is stale before building on it.
  With no plan, mark what you infer it was meant to do as a guess.
- **Keep what works, and keep the project's own style when adding to it**: layout, naming, tools, tests, commit and document forms, and its own plan or spec, which then stands in for `PLAN.md`.
  A convention it breaks is noted once, never fixed in passing.
- **A live job that failed is read from its own output first**: find the cause before changing anything, then propose the fix as a pull request with the failing case as a test.
  Nothing is changed by hand on the host; the owner's merge deploys it.
- **In a project that is not the user's own, commit nothing new at its root unless asked**: plan and records stay in the reply.

## Write the plan

**A sizeable job keeps one `PLAN.md` at the project's root, with only the headings the job needs**, short enough to reread whole each session.
Most need the requirements, numbered, in the user's words; decisions, a line each with what the choice beat and why, *(proposed)* until the user signs; milestones, each a slice that runs, with a done-when check on real input; and what is open.

- **Give every requirement the cheapest check that would catch its failure**, and show that each check fails on a deliberately bad version before its pass counts; one that passes both ways proves nothing.
- **Before a deploy, or a change to stored data that cannot be fetched again, have a way back and try it once**: the last good version, a restored copy.
- **A requirement or signed decision changes only with the user's sign-off, which their own words are**: a limit they give joins the requirements, a correction goes on the line it corrects, and a change of mind replaces what it overturns, the old line marked superseded.
- **The plan changes in the commit that made the change true**: a tick, a call, what comes next.
- **Three records sit beside it, a few lines each, written as the work happens, a small job's additions too**: `DEPENDENCIES.md`, everything outside the code the project depends on (accounts, credentials by name, never value, tools), each with its running cost and how it is removed; `verification.csv`, a row per check run (`date,commit,check,command,printed,result`); `costs.csv`, a row per stage (`date,stage,model,agents,minutes,dollars`), an estimate marked `est`.

## Build it

- **Wire the real path early, on a small slice**: real input through to real output, however crude, before refining any stage.
- **Once it works, make it elegant**: the first version that runs is the draft, so take out what it turned out not to need and finish what the user opens first to the best of its kind.
- **Commit each change that works and push it on your own branch; hold back a sequence still mid-step**, since a pushed commit cannot be tidied without a force-push.
  A repository that is or may become public commits under the host's no-reply address unless its owner set another, since history publishes it for good.
- **Go from one milestone to the next without asking**, telling the user what to open once the first slice runs.
  Stop only where the work would change a requirement or signed decision, a question only the user can settle blocks it, a spend limit would be passed, or a check still fails after two fixes and then a fresh look for the cause.
- **Tick a milestone on its own checks**: done-when passing on real input, what passed before still passing, the diff true to the plan.
  Where the real input is out of reach, use a stand-in, say so and leave the box open.
  **It gets a fresh reader of its own only where a fault would do harm before the end comes**: it moves money, holds a credential, sends private data off the machine or changes what cannot be undone.

## Prove it

Nothing is called done without proof, whatever its size, and a proof is something run or read this session, never a belief:

- **It was used for real** — the command run, the page opened, the letter read against its facts — not only tested.
- **It does everything asked, each limit and correction of the user's included, and breaks nothing that worked**.
- **A project handed over installs and runs from a fresh clone as its README says.**
- **Each figure worked out by a rule and acted on agrees with a source outside the project** — an amount, a rate, a date, a score — since code and tests written from one misreading pass together.
  Use a worked example from the rule's publisher or a reference tool, never your own expected values; where none can be reached, say "not independently checked" and where to confirm it.

## Hand work over

- **The session does the work itself unless an agent clearly pays**: the parts are independent and touch different files, the reading would flood the session, a fresh judge is needed, or the job is simple and easily checked.
- **Write the brief for a capable stranger**, who sees neither this conversation nor the plugin's start-up text: the goal, the limits, what was observed, with paths and the user's words, the git and other rules it must keep, and what to return; never your theory, which it would tend to confirm.
- **A judgement (a plan, a design, a hard bug, a review) runs on the session's model or a stronger one**; a cheaper one is for simple work that is easily checked.
- **What returns is a claim until you have re-run its evidence**, since an agent's mistakes read as confidently as its catches.
- **Before sizeable or costly work, give an estimate** in the terms the user pays in: a share of the allowance on a subscription, else money.
  **A limit they set is fixed**: check spend before any step that could pass it, stop at a clean commit short of it, and never raise it, split the work to get under it or drop a check to fit.

## Get one fresh reader

**Before middle or sizeable work, or words that matter, is sent, served, handed over or called finished, start one `manage-project:fresh-reader` agent**, even when told to "do the work yourself", which forbids passing the work on whole, not a second reader.
A plan that moves money or cannot be undone gets one before it is built on.

- **Give it the finished work, the request in the user's words or the plan, and the sources**, never your reasoning.
- **Scale it to what a mistake would cost**: minutes for a letter; for a project its tests, a real run, the whole diff and `keep-safe`'s Review it.
- **Judge against the plan and the project's own conventions, never taste**, in a review the user asks you for too: each finding carries its evidence, re-run, and the requirement or rule it breaks, and a preference is labelled as one.
- **Prove each fix**, a commit of its own, by a test that failed before and passes after, or the check re-run, then re-run every check on what ships; no second review, unless a fix itself touches money, a credential, private data or something that cannot be undone.

## Work with nobody watching

In a headless or scheduled run, or one told to ask nothing:

- **Size the job as ever; a `PLAN.md`, where it needs one, opens by saying it is unsigned.**
  Proceed on each question's recommended answer, recorded as an assumption; a security question takes the more private answer and waits.
- **Take no outward action** (publishing, deploying, messaging, spending, acting on an account): do the local part, list the step for the user, and return the work as a branch, never the default branch.
- **With no spend limit set, write the estimate into the plan** and stop at a clean commit at twice it.
- **A run that stops early says so in its first line** and leaves in the plan what is done, what stopped it and the step that resumes it.

## Report

**Open with what the user can open** (the command, the address, the file), then within one screen what was done, what is not proven and what waits for them.
**Name, for every check claimed, the command that ran it and what it printed, or the source it was read against**; one not run is reported as not run, never as "should pass".
Work that owed a fresh reader and had none is called unreviewed in the first line.
