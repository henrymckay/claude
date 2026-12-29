---
name: plan-project
description: >-
  How to plan work before starting it — one PLAN.md from a loose conversation:
  a frame wider than the brief, a fresh agent's challenge, one batch of
  questions; and a short plan for work that is not code. Load it before the
  first file of a new project or repo, however small, or of a new input,
  output or interface, before changing a PLAN.md, and before a claim, an
  application, an event or a comparison to act on — even if the user just says
  "new project" or "build me a small app".
---

# Plan the project

A project's plan lives in one `PLAN.md` at the repo root: what it must do, in the user's words, and the design that answers it.
It layers on `write-markdown`, settles what the skills leave open through `make-decisions`, classes every input and output through `secure-project`, and hands the build to `build-project`, the finished build to `review-project` and the project's end to `retire-project`.
Three mistakes account for most weak plans: interviewing the user section by section instead of drafting and asking only what the draft can't settle, design slipped into the requirements, and structure planned before a requirement needs it.

**In an existing project, ask first.** Where a repo already has a plan, spec or design document, check with the user whether to convert it to `PLAN.md` or keep it, and prefer `PLAN.md` unless they choose to keep theirs.

## When to plan

Plan a new project, and any build that adds an input, output or interface.
A fix or small change gets a short plan in the conversation, since a `PLAN.md` costs more than the change.
A new project, however tiny, is never a small change: it gets its `PLAN.md` before its first line of code.
To extend a project that has a `PLAN.md`, run the steps below on the new part alone and add it to that plan.
**Where a brainstorming or design skill has already run, take its output as this plan's input**: its framing and choices start the draft, cited as their source, and only the gaps go through the steps.
**To re-plan around a restated aim, rewrite the plan whole** through the same steps, since git keeps the old one:

- **Keep every requirement's and decision's number**, since commits, issues and `verification.csv` cite them; mark a dropped one superseded, naming what replaced it, and never reuse its number.
- **Collapse finished milestones to one line** with their range and closing date.
- **State once, at the top, which carried-over items are signed off and which are proposed**, not on each line.

## Plan work that is not code

A claim, an application, an event or a comparison to act on takes this section and none of the headings below; it holds what the start-up list loads `choose-model`, `make-decisions`, `review-project` and `write-markdown` for.

1. **Write a short plan in one file beside the work**, the notes already there if any: what done looks like and by when, the sources, the steps, and what was assumed.
2. **Tie each figure and claim to its source**, in the work or in the plan; one without is marked as an estimate or unconfirmed.
3. **Settle a clash between sources and write it down**: both values, the one used and why that source governs; the reply says so where it changes the result, and names each fact, amount or commitment you chose.
4. **Have the `reviewer` agent check the finished work before it is sent or acted on**, however small, in the foreground, given the work, the request and the sources, never your reasoning; a new one reads the fixes, a third only where that one finds a fault that changes the result, and the reply says what still fails.
5. **Leave the file so a later session can carry on from it alone**: what is done, what is open, and the next step with its date.

Sending, filing, booking and paying are outward actions, the user's to approve (`make-decisions`, Escalate only these).
Two things earn more:

- **A step that cannot be undone, or commits far more than the work costs** — `plan-checker` challenges the short plan first (step 8 below).
- **A part that is code or will be run again** — it gets a `PLAN.md`.

## Lay it out

**Read `references/skeleton.md` before drafting or filling in any section of a `PLAN.md`**: the form of each line, the skill behind each section, and how a library or content repo reads the headings.
Every plan has these headings in this order, "None" under one with nothing to say, so a settled blank reads differently from a forgotten one:

- **`# <project>`** — what it does and for whom, in one sentence, then the Records line: `DEPENDENCIES.md`, `costs.csv` and `verification.csv`.
- **`## Brief`**, the user's — `### Goal`, `### Terms`, `### Requirements` (R1, each with its cost), `### Not yet`.
- **`## Design`**, Claude's answer — `### Inputs`, `### Data flow`, `### Outputs`, `### Interface`, `### Runs on` (each host and its cost, the way back, teardown, threat model, unattended runs), `### Errors`, `### Decisions` (D1 <choice> over <alternatives> — why; cost; source; *(proposed)*).
- **`## Delivery`**, the order and the checks — `### Verification` (a check for each requirement, the acceptance run, the challenge), `### Milestones` (- [ ] M1 <name> — R1, R2; done when <check>).
- **`## Open`**, still the user's to settle — `### Assumptions` (A1), `### Questions` (Q1, with a recommended answer), `### Ideas` (I1, not built).

The plan never copies what the three record files hold, including what the build creates on each host and every credential, tool and connector (`build-project`, Keep the records).

**Runs on says the way back**, or it gets worked out after the first bad deploy or lost disk:

- **Each deployed artefact** names how it returns to its last good version, and the milestone that tries it once.
- **Each store whose data cannot be fetched again** (private records, hand-entered data, history the source no longer serves) names its backup, how long one is kept, and the milestone that runs a restore from it into a scratch copy.

A project that deploys nothing skips the first, and one whose data can all be fetched again the second; the plan names the host's own way of each, from its docs.

## Go from conversation to plan

Draft the whole plan first and ask afterwards: a draft shows which gaps change the design, and lets the user react rather than invent.

- **Wrong** — "What storage do you want? Which scheduler?", one message per section.
- **Right** — a full draft with the house picks filled in, then one message: "A3 assumes Parquet; D2 picks launchd over cron because …; Q1 needs you — recommended: yes."

**Planning runs on Opus**: a prompt calling the project small or urgent shortens the plan, never changes its model; only the user naming one does.
A session that started on Opus plans in place: with a person present, first suggest `/effort high` unless it is set higher.
Any other session hands steps 2 to 7, for the draft and the batch, to an Opus subagent, which then answers step 8's challenge (`choose-model`, Hold a stage on its model).

1. **Start in plan mode**, unless nobody is present; its approval is the plan's sign-off.
2. **Gather before asking.** Read the conversation, the repo, any neighbouring repo it reads from or feeds, and samples of the real input data.
   Where the input needs a credential, ask for it now and record a sample response, the first test fixture (`write-tests`).
   Never ask what a file, a command or a quick check can answer.
3. **Frame it wider than the brief**, which names what the user thought of today; the design has to fit the domain and outlast the next request.
   Search the web and read the current docs of the libraries and the comparable tools, not memory alone, and record each source beside the assumption or decision it informed; a claim that could not be checked is an assumption marked unverified, never a decision's source.
   - **Learn the domain's language**: practitioners' names, the standard data shapes and units, the formats and libraries to reuse rather than build.
     Take the Terms from it, over the user's word where they differ, recorded as an assumption.
   - **Place the project**: who reads its outputs, which projects feed it or read from it, and what it plausibly grows into shape the names and the seams between stages (`make-decisions`, Decide from the general case); the growth itself goes under Not yet.
   - **Look past these skills**: where a language, framework or domain has no skill here, `references/research.md` says how to find, vet and propose an outside one; installing it is the user's step, never yours.
   - **Compare two or three designs** for each structural choice against comparable tools, the losers recorded under Decisions.
   - **Aim at the best in class**: the Interface says what that is for each surface (`design-interface`, Set the bar; the strongest tools found), and the milestones reach it unless the user lowers it.
   - **Keep under Ideas**, with its case, a capability nobody asked for or a better shape for something the user fixed, so the user sees it outside the design.
4. **Extract the requirements.** Pull every statement of intent out of the conversation, merge duplicates, and number what remains in the user's words.
   Where two statements conflict, the later one wins, recorded as a question if it matters.
   Keep requirements to *what*; a *how* the user insisted on stays one, and one they only floated becomes a decision.
   **Hold each requirement as stated unless you can propose something better, never something worse**: an alternative that gives up any part of what was asked (a live read turned into a nightly copy, a named store into a local one) is worse, however much simpler, even where a house pick favours it.
   A conflict with a house pick is raised, never settled inside a proposed decision: a better alternative waits for the user, and with nobody present the requirement is built as stated and the alternative goes under Ideas.
5. **Draft every section from the skill that owns it** (listed in the skeleton, with the first milestones), pointing at that skill rather than restating it.
   Each Verification line is a check `write-tests` would accept.
   Size the work from the inputs' size and frequency: where speed or memory matters, the budget is a requirement with a timed check; where it plainly doesn't, a decision says so.
6. **Settle each gap from precedent, and leave as a question only what `make-decisions` escalates**, each with a recommended answer, so the user can reply "yes" or by number.
   Cite the nearest answered decision in one line, and record what was assumed in place of an answer under Assumptions, with what changes if it is wrong; a requirement Claude inferred rather than heard is an assumption too, so the Brief stays the user's.
   A house pick is a default: where research shows it fits this project badly, choose otherwise and record a proposed decision naming the skill and section it overrides, which approval of the plan signs; later, ask first (Keep it current).
7. **Check the draft against itself**: every requirement cited by a milestone and a Verification line, every term used in one sense, every decision consistent with the Outputs, Interface and Runs on it touches, and every requirement checkable — a vague word such as fast, secure or robust gets a measure or a question, or the build picks one reading of two.
8. **Have the plan challenged before it is shown or built**, since a planner rereading its own draft keeps its frame: start the `plan-checker` agent with the draft, the brief in the user's words and where the inputs are, never your reasoning.
   - **Answer every finding in the plan**, by a change or the reason it stands; what only the user can settle joins the batch, and with nobody present each answer is *(proposed)*.
     One round is enough, unless an answer replaces the frame or a structural choice.
   - **Record it on Verification's Challenge line.** An unapproved plan without that line is challenged whole, whoever drafted it; any other, only in what a later change touches.
   - **Skip it only for a fix planned in the conversation**, saying there that it was skipped and why.
     Work that is not code takes it only for the step that earns it, and an edit that leaves every requirement, decision and milestone as it was, a tick included, needs none.
9. **Ask once, in one batch**: the questions with their recommendations, as multiple choice where the options are few; the proposed decisions, assumptions and ideas listed by ID, each decision with its alternatives, cost and source; the decisions settled by precedent as one counted line (`make-decisions`); what the challenge changed or left open; and a line on what Claude would push back on in the brief.
   Each line stands alone, since approval signs only what the batch shows; ask again only where an answer opened a question the first couldn't have asked.
10. **Fold the answers in.** Each confirmed assumption or answered question moves into Requirements or Decisions; each overridden one changes the sections it touched.
11. **Call the plan complete when every question is answered** — an assumption the user's reply leaves alone counts as confirmed, and a question only the build can settle stays under Open — then present it in plan mode, and on approval write `PLAN.md` and commit it.
12. **Invoke `build-project` before the first line of code**; sessions that went from this skill straight to the code ran no review.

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

## Write it for Claude

- **Cite by ID.** A milestone, check or plan-mode step that names R4 shows what it serves, and a requirement nothing cites is visibly unbuilt.
- **Use the Terms everywhere**, in the plan and in the code: a second name reads as a second thing.
- **Write what is decided as fact** — "Each day is written to its own file" — mark what Claude decided alone *(proposed)*, or *(by precedent)* where `make-decisions` settled it, and put what only the user can settle under Open; a "could" in the Design gets built as either.
- **Write each decision as one entry, its rejected alternative and source included**: without the alternative it gets reopened, or quietly reversed by a build that means well; without the source nobody can check it.
- **Keep only what changes the build.** A line no milestone or check would read differently without belongs in the README.

## Keep it current

- **Change a requirement or decision only with the user's sign-off.** When work would overturn a decision, add a requirement, build something from Not yet or override a skill, say so in a plan-mode plan, so the approval covers the change.
- **Trim at sign-off.** Drop the *(proposed)* marks it covers, and history that changes nothing anyone does (dated quotes, "was:" trails, how a decision got there), since git keeps it.
- **Hold the plan to about 5,000 words, and cut it back as soon as it passes, without waiting for sign-off**, since a longer one is read in part.
Cut text, never records: each decision becomes one line (the choice, the alternative it beat, its cost and a pointer to the evidence), test logs and long reasoning move to the pull request or skill they belong to, a figure stated in several decisions moves to one table, and finished milestones collapse to a line.
In any trim every ID and each decision's substance stay; a cut that would change one is raised like any other change.
- **Keep the next steps in the plan.** Where work continues past the milestones, a `Next` list of five to ten lines under Milestones holds what comes next, in order, for a fresh session.
- **Update it with the code.** Tick the milestone, move out of Not yet what the user signed off building, record the build's assumptions, its calls as proposed decisions and its ideas, and commit `PLAN.md` with the change that made it true.
A proposed decision that only fills a gap the skills leave is built on and raised in the milestone report.
