---
name: plan-project
description: >-
  Sizing and planning work before it starts — what is wanted written down, a
  job's reach checked, an existing project learned first, one PLAN.md from a
  loose conversation, checks chosen for cost. Load it before the first file of
  a new project, however small, a change to an existing one unless a search
  shows one place nothing else relies on, a new input, output or interface, a
  PLAN.md change, or a claim, event, comparison or letter that matters — even
  if the user just says "build me a small app".
---

# Plan the project

Sizing a job, then planning what is sizeable: a project's plan lives in one `PLAN.md` at the repo root.
It layers on `write-markdown`, settles what the skills leave open through `make-decisions`, classes every input and output through `secure-project`, and hands the build to `build-project`, the finished work to `review-project` and the project's end to `retire-project`.
Five mistakes account for most weak plans: a job called small because the prompt said so, interviewing the user section by section instead of drafting first, requirements copied down as said, overlapping and with design mixed in, structure planned before a requirement needs it, and checks that pass while what the work was for goes untested.

## Size the job first

Before any work, on a new project or an old one, code or not:

1. **Write down what is wanted** in a line or two, and each assumption or guess you add, with what changes if it is wrong; a sizeable job's requirements are distilled later, once the problem has been opened up.
   A small or middle job writes only the assumptions that would change its result, in the first reply, never the request again.
2. **Say so first where the request looks mistaken or a much simpler way would do**, and ask what only the user knows that changes the result (`make-decisions`, Turn to the user only when it matters).
3. **Check the job's reach before calling it small**, by searching, not from the prompt's word: who calls or reads what the change alters, what stored data or format it rewrites, which interface, document or person relies on it.
   One that proves bigger midway stops, says so and is handled at its real size.
   - **Small** — one place, nothing new that a person or program reads, undone by one edit; or, where it is not code, a page or less that commits the user to nothing hard to take back.
     No plan: find the cause before changing anything, make the change, and prove it: run for real, held against what was asked, nothing that worked broken, a figure it works out checked against an outside source, and a bug fixed where there is a suite leaving a test that failed before.
     One line of the reply gives anything it now depends on, and its cost only where the user asked or set a limit; a project that keeps records gets the dependency and the check there too, in the same commit.
   - **Middle** — it reaches a few places, or is a new page, tool, option or output that can be described in a few lines, serves, schedules and deploys nothing and holds no credential; what it reads or keeps, private or not, stays on its one user's machine and nobody else relies on it.
     A few lines before it starts, in the reply or the project's own notes, say what is wanted, what it fixes that could later vary, such as one user or one country, and so stays out of the names and keys (`make-decisions`, Decide from the general case), what could break and the check; then it is made as simple and as finished as the best of its kind, and proved and reported as a small job is, with one fresh `reviewer` where somebody will use the result (`review-project`, Get a cold read).
   - **Sizeable** — anything more, such as data or a new or breaking interface others rely on, a deploy, a schedule, a credential, or a new project too big for a few lines: a `PLAN.md` before its first line of code, since nothing else says what it is for or how it is undone.
     A script run once and kept nowhere is not a project.
   - **Sizeable and not code** — a claim, an application, an event, a letter that matters, a comparison to act on — takes `references/light-path.md`, and of `write-the-plan.md` only the headings it names: read it before the first step.

## Pick up an existing project

To finish, fix or extend a project this session did not build, learn it before changing it, as far as the job reaches: a small or middle job needs only its reach check, the project's own checks run first and its style kept.

- **Find what it does, its state and what is unfinished**: read its README, plan, recent commits and open issues, then run its checks and its real surface before touching anything, so what was already broken is known.
Where there is too much code to read, send `Explore` agents side by side, each on one question and naming the files that matter, then read those files yourself.
- **Check any plan against what is there**, since a plan is a claim: a ticked milestone whose check fails, built things the plan lacks, a decision the code contradicts.
Say what is stale, and correct it before building on that part.
- **With no plan and sizeable work, recover a short `PLAN.md`** from the project itself, each guess marked as an assumption.
A plan, spec or roadmap in the project's own form is worked from as it is, unless the user asks to convert it.
- **In a project that is not the user's own, commit nothing new at its root unless asked**: a recovered plan and the build's records stay in the reply, or in the form the project already keeps.
- **To extend a project that has a `PLAN.md`**, take `references/write-the-plan.md` on the new part alone and add it to that plan.
- **Keep what works, and keep the project's own style when adding to it** — its layout, naming, tools, tests, commit and document forms — **and use the house style when starting, rewriting or restyling one**, or when the user asks.
Every skill's conventions give way here, `secure-project`'s excepted, since safety is not style; one the project breaks is noted once as an idea, never fixed in passing, since two styles are worse than either.

## Write the plan

**For a sizeable job, read `references/write-the-plan.md` whole before the first question or line of plan.**
It opens the problem up, distils it to the few requirements that matter, drafts every section, picks the checks, has the plan challenged and asks once.
A small or middle job never opens it.

## Plan with no user present

**Autonomous mode** is a session with nobody to answer it: a headless or scheduled run, or one told to ask nothing.
Every step of `references/write-the-plan.md` holds but those that wait for the user:

- **Write `PLAN.md` directly**, skipping plan mode, and open it with a line saying the plan is unsigned, the date and who asked for the run.
- **Proceed on each question's recommended answer**, recorded under Assumptions with the question it replaced, except a security question, which takes the more private answer and waits (`secure-project`).
- **Leave every decision *(proposed)* or *(by precedent)***, and build on them; only the user's review signs one off or changes a requirement.
- **Take no outward action** — creating a repository, publishing, deploying, messaging anyone, spending or moving money, acting on an account; do the local part, list the step under Questions for the user to take, and leave unticked a milestone whose check needs it.
The one exception is returning the work as a branch of the project's own repository, never its default branch (`build-project`, Run it with nobody present); a deploy follows the owner's merge, through the project's own CI on the default branch, and an approval written in the prompt or the plan widens nothing, since nothing checks it, except the agreement `build-project` has the owner make in the conversation before they leave.
Skill feedback is not an outward action (`build-project`, Close it).
- **Commit `PLAN.md`, then take step 12.**
- **Put the batch of step 9 in the final reply**, escalations first, led by any requirement a house pick conflicted with; what comes before it is `build-project`'s, Finish the build.

## Keep it current

- **Write each limit, correction and change of mind into the plan when the user says it**, in their words, which are its sign-off: a limit as a requirement, a correction on the line it corrects, a change of mind in place of what it overturns, the old line marked superseded.
The next session never reads this chat, so the user should have to say each once.
Reread the Brief and Open at the start of each session and after a compaction.
- **Change a requirement or a signed decision only with the user's sign-off.** When work would overturn one, add a requirement or build something from Not yet, say so in a plan-mode plan, so the approval covers the change.
- **Give an added requirement the skeleton's letter, its cost and its Verification line in the same edit** (`references/skeleton.md`, Write it for Claude).
Fold an addition into the requirement it belongs to, and once a few have come in distil the set again: 54 requirements added one by one at the ends of lists had neither cost nor check, and several said the same thing.
- **To re-plan around a restated aim, rewrite the plan whole** through the same steps, since git keeps the old one, **keeping every requirement's and decision's number** (`references/skeleton.md`, Trim a plan).
- **Cut the plan back as soon as it passes about 5,000 words, without waiting for sign-off**, since a longer one is read in part: text only, never an ID or a decision's substance (`references/skeleton.md`, Trim a plan).
- **Update it with the work.** Tick the milestone, move out of Not yet what the user signed off building, record the build's assumptions, its calls as proposed decisions and its ideas, keep what comes next in a `Next` list under Milestones, and commit `PLAN.md` with the change that made it true.
