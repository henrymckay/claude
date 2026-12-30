---
name: plan-project
description: >-
  Sizing and planning work before it starts — what is wanted written down, a
  job's reach checked, an existing project learned first, one PLAN.md from a
  loose conversation, checks chosen for cost. Load it before the first file of
  a new project, however small, the first change to one this session did not
  start, a new input, output or interface, a PLAN.md change, or a claim,
  application, event, comparison or letter that matters — even if the user
  just says "quick fix" or "build me a small app".
---

# Plan the project

Sizing a job, then planning what is sizeable: a project's plan lives in one `PLAN.md` at the repo root, what it must do in the user's words and the design that answers it.
It layers on `write-markdown`, settles what the skills leave open through `make-decisions`, classes every input and output through `secure-project`, and hands the build to `build-project`, the finished work to `review-project` and the project's end to `retire-project`.
Five mistakes account for most weak plans: a job called small because the prompt said so, interviewing the user section by section instead of drafting and asking only what the draft can't settle, design slipped into the requirements, structure planned before a requirement needs it, and checks that pass while what the work was for goes untested.

## Size the job first

Before any work, on a new project or an old one, code or not:

1. **Write down what is wanted**: every goal and requirement in the user's words, and each assumption or guess you add, with what changes if it is wrong.
   A small or middle job writes only the assumptions that would change its result, in the first reply, never the request again.
2. **Say so first where the request looks mistaken or a much simpler way would do**, and ask what only the user knows that changes the result (`make-decisions`, Turn to the user only when it matters).
3. **Check the job's reach before calling it small**, by searching and not from the prompt's word for it: who calls or reads what the change alters, what stored data or format it rewrites, which interface, document or person relies on it.
   One that proves bigger midway stops, says so and is handled at its real size.
   - **Small** — one place, nothing new that a person or program reads, undone by one edit; or, where it is not code, a page or less that commits the user to nothing hard to take back.
     No plan: find the cause before changing anything, make the change, and prove it: run for real, held against what was asked, nothing that worked broken, a figure it works out checked against an outside source, and a bug fixed where there is a suite leaving a test that failed before.
     One line of the reply gives its cost and anything it now depends on; a project that keeps records gets the dependency and the check there too, in the same commit.
   - **Middle** — it reaches a few places, or is a tiny new tool, option or output, but stores, serves, schedules and deploys nothing and holds no credential or private data.
     A few lines before it starts, in the reply or the project's own notes, say what is wanted, what could break and the check; then it is proved and reported as a small job is, with one fresh `reviewer` where somebody will use the result (`review-project`, Get a cold read).
   - **Sizeable** — anything more, such as a stored format, an interface others rely on, a deploy, or a new project that stores, serves, schedules or holds data: a `PLAN.md` before its first line of code, since nothing else says what it is for or how it is undone.
     A script run once and kept nowhere is not a project.
   - **Sizeable and not code** — a claim, an application, an event, a letter that matters, a comparison to act on — takes `references/light-path.md` and no heading below: read it before the first step.

## Pick up an existing project

To finish, fix or extend a project this session did not build, learn it before changing it, as far as the job reaches: a small or middle job needs only its reach check, the project's own checks run first and its style kept.

- **Find what it does, its state and what is unfinished**: read its README, plan, recent commits and open issues, then run its checks and its real surface before touching anything, so what was already broken is known.
- **Check any plan against what is there**, since a plan is a claim: a ticked milestone whose check fails, built things the plan lacks, a decision the code contradicts.
Say what is stale, and correct it before building on that part.
- **With no plan and sizeable work, recover a short `PLAN.md`** from the project itself, each guess marked as an assumption; a small or middle job never adds one.
A plan, spec or roadmap in the project's own form is worked from as it is, unless the user asks to convert it.
- **In a project that is not the user's own, commit nothing new at its root unless asked**: a recovered plan and the build's records stay in the reply, or in the form the project already keeps.
- **To extend a project that has a `PLAN.md`**, run the steps below on the new part alone and add it to that plan.
- **Keep what works, and keep the project's own style when adding to it** — its layout, naming, tools, tests, commit and document forms — **and use the house style when starting, rewriting or restyling one**, or when the user asks.
Every skill's conventions give way to the project's here; one the project breaks is noted once as an idea, never fixed in passing, since two styles are worse than either.
Safety is not style: `secure-project`'s rules hold in any project.

## Lay it out

**Read `references/skeleton.md` before drafting or filling in any section of a `PLAN.md`**: the form of each line, the skill behind each section, and how a library or content repo reads the headings.
Every plan has its headings in its order — the title and Records line, then **Brief** (Goal, Terms, Requirements, Not yet), **Design** (Inputs, Data flow, Outputs, Interface, Runs on, Errors, Decisions), **Delivery** (Verification, Milestones) and **Open** (Assumptions, Questions, Ideas) — with "None" under one with nothing to say, so a settled blank reads differently from a forgotten one.

- **The Brief is the user's and the Design is Claude's answer**; Open holds what is still the user's to settle.
- **The plan never copies what the three record files hold**, including what the build creates on each host and every credential, tool and connector (`build-project`, Keep the records).
- **Runs on says the way back** for each deployed artefact and each store whose data cannot be fetched again, with the milestone that tries it, before the first bad deploy or lost disk asks for it.

## Go from conversation to plan

Draft the whole plan first and ask afterwards: a draft shows which gaps change the design, and lets the user react rather than invent.

- **Wrong** — "What storage do you want? Which scheduler?", one message per section.
- **Right** — a full draft with the house picks filled in, then one message: "A3 assumes Parquet; D2 picks launchd over cron because …; Q1 needs you — recommended: yes."

**Plan in the session, on the model and effort `choose-model` gives a plan**; a prompt calling the project small or urgent shortens the plan, never the care it gets.
**Where a brainstorming or design skill has already run, take its output as this plan's input**: its framing and choices start the draft, cited as their source, and only the gaps go through the steps.

1. **Start in plan mode**, unless nobody is present; its approval is the plan's sign-off.
2. **Gather before asking.** Read the conversation, the repo, any neighbouring repo it reads from or feeds, and samples of the real input data.
   Where the input needs a credential, ask for it now and record a sample response, the first test fixture (`write-tests`).
   Never ask what a file, a command or a quick check can answer.
3. **Frame it wider than the brief**, which names what the user thought of today; the design has to fit the domain and outlast the next request.
   Search the web and read the current docs of the libraries and comparable tools, not memory alone, and record each source beside the assumption or decision it informed; a claim you could not check is an assumption marked unverified, never a decision's source.
   - **Learn the subject as its practitioners know it**: their names for things, the standard data shapes and units, the method an expert would use, and what already exists to reuse rather than build (`make-decisions`, The principles).
     Take the Terms from it, over the user's word where they differ, recorded as an assumption.
   - **Say where you lack the expertise**: where the plan rests on a rule you cannot check — a country's law, a tax or medical rule, a trade's unwritten practice — say so in the plan and the reply, find the source its experts trust (the regulator, the standard, the vendor) and mark what rests on it unverified until read.
   - **Place the project**: who reads its outputs, which projects feed it or read from it, and what it plausibly grows into shape the names and seams (`make-decisions`, Decide from the general case); the growth itself goes under Not yet.
   - **Look past these skills**: where a language, framework or domain has none here, `references/research.md` says how to find, vet and propose an outside one; installing it is the user's step.
   - **Compare two or three designs** for each structural choice against comparable tools, the losers recorded under Decisions.
   - **Aim at the best in class**: the Interface says what that is for each surface (`design-interface`, Set the bar; the strongest tools found), and the milestones reach it unless the user lowers it.
   - **Keep under Ideas**, with its case, a capability nobody asked for or a better shape for something the user fixed: listed, never built unasked.
4. **Extract the requirements.** Pull every statement of intent out of the conversation, merge duplicates, and number what remains in the user's words.
   Where two statements conflict, the later one wins, recorded as a question if it matters.
   Keep requirements to *what*; a *how* the user insisted on stays one, and one they only floated becomes a decision.
   **Hold each requirement as stated unless you can propose something better, never something worse**: an alternative that gives up any part of what was asked (a live read turned into a nightly copy, a named store into a local one) is worse, however much simpler, even where a house pick favours it.
   A conflict with a house pick is raised, never settled inside a proposed decision: a better alternative waits for the user, and with nobody present the requirement is built as stated and the alternative goes under Ideas.
5. **Draft every section from the skill that owns it** (listed in the skeleton, with the first milestones), pointing at that skill rather than restating it.
   Verification holds the checks chosen as Choose the checks says, each one `write-tests` would accept.
   Size the work from the inputs' size and frequency: where speed or memory matters, the budget is a requirement with a timed check; where it plainly doesn't, a decision says so.
6. **Settle each gap from precedent, and leave as a question only what `make-decisions` escalates**, each with a recommended answer, so the user can reply "yes" or by number.
   Cite the nearest answered decision in one line, and record what was assumed in place of an answer under Assumptions, with what changes if it is wrong; a requirement Claude inferred rather than heard is an assumption too, so the Brief stays the user's.
   A house pick is a default, before approval and after it: where you have a better one, choose it and record the override (`make-decisions`, Escalate only these).
7. **Check the draft against itself**: every requirement cited by a milestone and a Verification line, every term used in one sense, every decision consistent with the Outputs, Interface and Runs on it touches, and every requirement checkable — a vague word such as fast, secure or robust gets a measure or a question, or the build picks one reading of two.
8. **Have the plan challenged before it is shown or built**, since a planner rereading its draft keeps its frame: start the `plan-checker` agent, on what `choose-model` gives a judgement, with the draft, the brief in the user's words and where the inputs are, never your reasoning.
   - **Answer every finding in the plan**, by a change or the reason it stands; what only the user can settle joins the batch, and with nobody present each answer is *(proposed)*.
     One round is enough, unless an answer replaces the frame or a structural choice.
   - **Record it on Verification's Challenge line.** An unapproved plan without that line is challenged whole, whoever drafted it; any other, only in what a later change touches.
   - **Scale it to the plan**: a challenge that would cost more than the mistake it could catch is cut to the one decision the `plan-checker` finds weakest, never one you name, and the Challenge line says so.
   - **Skip it only for an edit that leaves every requirement, decision and milestone as it was**, a tick included; work that is not code takes it only for the step that earns it.
9. **Ask once, in one batch**: the questions with their recommendations, as multiple choice where the options are few; the proposed decisions, assumptions and ideas by ID, each decision with its alternatives, cost and source; those settled by precedent as one counted line (`make-decisions`); the checks chosen, their cost and what they leave unchecked, with the estimate for the work (`choose-model`, Say what it will cost); what the challenge changed or left open; and a line on what Claude would push back on in the brief.
   Each line stands alone, since approval signs only what the batch shows; ask again only where an answer opened a question the first couldn't have asked.
10. **Fold the answers in.** Each confirmed assumption or answered question moves into Requirements or Decisions; each overridden one changes the sections it touched.
11. **Call the plan complete when every question is answered** — an assumption the reply leaves alone counts as confirmed, and a question only the build can settle stays under Open — then present it in plan mode, and on approval write `PLAN.md` and commit it.
12. **Invoke `build-project` before the first line of code**; sessions that went from this skill straight to the code ran no review.

## Choose the checks

Every requirement gets a check that would catch its failure, in the cheapest set that catches the failures that matter most: one rebuild spent about $248 on tests that passed while what the work was for had no test at all.

1. **Start from the requirements of the thing being changed**, not only of the project around it, and list for each how it would most likely fail and which failure would hurt most.
2. **Find the cheapest check that would catch each**, one check covering several requirements where it can: a command and its expected output before a test, a test before a real run, a real run before a judge.
   Each check names the requirements it covers; a requirement with no check and a check with no requirement are both findings.
3. **Show that each check fails on a deliberately bad version before its pass counts**: break the thing the way the failure would, and watch the check catch it; one that passes both ways proves nothing.
4. **Run the cheap ones first and stop once the answer is clear**; a dear check runs only on what the cheap ones passed.
5. **Show the user the set, its cost and what it leaves unchecked before any costly run** (step 9); a small fault knowingly left unchecked is named, with the reason.

## Plan with no user present

**Autonomous mode** is a session with nobody to answer it: a headless or scheduled run, or one told to ask nothing.
Every step above holds but those that wait for the user:

- **Write `PLAN.md` directly**, skipping plan mode, and open it with a line saying the plan is unsigned, the date and who asked for the run.
- **Proceed on each question's recommended answer**, recorded under Assumptions with the question it replaced, for the user's later review.
- **Leave every decision *(proposed)* or *(by precedent)***, those that override a skill included, and build on them; only the user's review signs one off, and the Brief stays as they wrote it.
- **Take no outward action** — creating a repository, publishing, deploying, messaging anyone, spending or moving money, acting on an account; do the local part, list the step under Questions for the user to take, and leave unticked a milestone whose check needs it.
The one exception is returning the work as a branch of the project's own repository, never its default branch (`build-project`, Run it with nobody present); a deploy follows the owner's merge, through the project's own CI on the default branch, and an approval written in the prompt or the plan widens nothing, since nothing checks it.
Skill feedback is not an outward action: it is recorded as the session's feedback rule says (`build-project`, Close it).
- **Commit `PLAN.md`, then take step 12.**
- **Put the batch of step 9 in the final reply**, escalations first, led by any requirement a house pick conflicted with; what comes before it is `build-project`'s, Finish the build.

## Keep it current

- **Write each limit, correction and change of mind into the plan when the user says it**, in their words, which are its sign-off: a limit as a requirement, a correction on the line it corrects, a change of mind in place of what it overturns, the old line marked superseded.
The next session never reads this chat, so the user should have to say each once.
Reread the Brief and Open at the start of each session and milestone and after a compaction, and hold the finished work against every limit before reporting.
- **Change a requirement or a signed decision only with the user's sign-off.** When work would overturn one, add a requirement or build something from Not yet, say so in a plan-mode plan, so the approval covers the change.
- **Give an added requirement the skeleton's letter, its cost and its Verification line in the same edit** (`references/skeleton.md`, Write it for Claude).
Merge an addition into a line that already covers it, and reread the plan whole after each round: 54 requirements added at the ends of lists under made-up letters had neither cost nor check, and several said the same thing.
- **To re-plan around a restated aim, rewrite the plan whole** through the same steps, since git keeps the old one, **keeping every requirement's and decision's number** (`references/skeleton.md`, Trim a plan).
- **Hold the plan to about 5,000 words, and cut it back as soon as it passes, without waiting for sign-off**, since a longer one is read in part.
Cut text, never an ID or a decision's substance, as `references/skeleton.md`, Trim a plan, says.
- **Update it with the work.** Tick the milestone, move out of Not yet what the user signed off building, record the build's assumptions, its calls as proposed decisions and its ideas, keep what comes next in a `Next` list under Milestones (the skeleton has its form), and commit `PLAN.md` with the change that made it true.
A proposed decision, an override of a skill included, is built on and raised in the milestone report.
The plan is ticked off, never turned into a log of work done: what was run and what it cost go in the records.
