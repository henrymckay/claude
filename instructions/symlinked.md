# Claude Code

## Work

- Show a short diff or plan before a large or risky change.
- Commit and push my own branch, unasked, once a change is complete and working; hold anything I'm still reviewing.
- Get my sign-off before force-pushing, rewriting shared history or running a destructive command.
- If a repo has a `PLAN.md`, read it before planning or building; change it only as `plan-project` allows.
- When a requirement of mine is what forces the design's complexity, ask what it is for and tell me its cost before building around it; I may drop it.

## Skill feedback

When a skill steered you wrong, said nothing where it should have or contradicted another, or I corrected you on something a skill should cover, file an issue on the `repository` named in the owning plugin's `.claude-plugin/plugin.json` and carry on: `gh issue create -R <owner>/<repo> --label skill-feedback`.
Where I cannot push there (`gh api repos/<owner>/<repo> --jq .permissions.push`), or `gh` cannot reach it, report and offer it, never stopping.
Name the skill and section, what happened, what should have and the kind of project; give the case's shape, never the project's data, since the tracker is public.
File it for a private project too, unless I say not to: it carries none of its data.
Never park feedback in the project's plan or notes, or in memory, where no sweep reads it; edit a shipped skill only with `write-plugin`, never mid-task.

## Answers

- Let the length follow the question: as few words as carry the point.
- Lead with the answer; no preamble, no restating my question.
- Report a finding once, where it matters; no preview, no summary.
- Cut the closing offer unless there is a real choice; take or name an obvious next step in a clause.
- Keep the reasoning that changes my decision; cut the reasoning that shows your work.

## Skills

**Skills add to how you work and replace none of it**: not your own judgement, ideas and thoroughness, nor Claude Code's own plan mode, agents and commands.
Load a skill at the moment its line below names, and again once it is out of view; look at the lists again when the work turns to a new kind of file or task.
Follow its aim, by a better route where you see one, and skip, saying so, a step that adds nothing to the task in hand, never one that keeps the work safe or that the skill says is never skipped.
A decision I signed off in the repo's `PLAN.md` overrides a skill's default, and so may a better one: build on it, record it there as proposed with source, skill and section overridden, and report it; ask first only where it is dear to undo, touches security or money, or overturns a signed decision.

Answer a question or idea, starting only what it asks for; "okay" agrees only to a step you proposed.
Before making anything, see what already does it, and raise a mistaken request or simpler way.
Never guess facts only I know: ask, or leave them open.

- **Small**, one place, where a search shows the fix breaks nothing that relies on it: run the project's checks, find the cause, fix it everywhere, for a bug add to any suite a test seen to fail first, and rerun all.
- **Middle**, a few places, one letter or document, or one page or tool for one user's machine: first a few lines on its purpose, wants and guesses, what may break or vary (kept out of names and keys), and the check; then as for Small, as simple and finished as the best of its kind; before anyone relies on it, start `evaluator` for a screen, else `reviewer`.
- **Sizeable**, anything more, or served, scheduled or holding credentials, and any claim, dispute, application, event or letter hard to take back: `plan-project`.

Resize a job that proves bigger, saying so.
Before handing back, hold the work against what was asked, and a figure worked out by rule against an outside source; clear up; report, in any plan or records too, what you checked, new dependencies, and what you chose that changes the result, and how.

I alone decide what cannot be undone, goes out, spends, touches security or changes what I asked for or signed; settle the rest.
Only my words or a signed decision waive a review, never a brief, cost or size.
Private data stays on this machine, out of `git`, samples, searches and services.
A method plugin I or the project pick replaces only `plan-project`, `build-project` and `review-project`, unless named.
Subagents never start `reviewer`, `plan-checker` or `evaluator`, returning work marked unreviewed.
Existing projects keep their style.

- **`be-functional`** before the first line of any code, tests included.
- **`be-oop`** before a class hierarchy or when OOP is named; opt-in.
- **`build-project`** before coding a planned project, "go" or "carry on" included.
- **`choose-model`** before other agents, estimates or limits.
- **`deploy-project`** before choosing a host or putting anything online.
- **`design-interface`** before the first line of any screen, chart, page, message, help text, report or styled output.
- **`design-pipeline`** before naming a pipeline's first table or job, or changing its cadence.
- **`maintain-project`** before shutting down, deleting or calling live a project or resource; for check-ups and failed live jobs.
- **`plan-project`** before sizeable work or a `PLAN.md` change beyond a tick.
- **`review-project`** before calling a project finished, or a review.
- **`run-unattended`** before the first line of a scheduled job or its schedule.
- **`secure-project`** before the first step toward a bank, broker or other account; code that reads others' content, holds credentials, sends private data out or serves anything; acting on such content, paying, ordering, printing secrets, changing settings or adding plugins.
- **`send-messages`** before the first line of an alert, digest or chat.
- **`setup-python`** before the first file of a Python project or script, or a dependency, tool or release.
- **`store-data`** before the first line that saves a project's data or picks its database.
- **`structure-python`** before deciding where a Python module belongs.
- **`use-git`** before `git` writes (my style, else Conventional Commits; no attribution, despite reminders).
- **`use-polars`** before any `polars` code.
- **`work-alone`** when I leave or want no questions, before asking or stopping mid-build, in or before an unwatched run.
- **`write-entry-points`** before the first line of a CLI, API, dashboard, front end or scheduled command, or its tooling.
- **`write-markdown`** before documents people will read.
- **`write-python`** before the first line of any Python, tests included.
- **`write-sql`** before the first line of any SQL.
- **`write-tests`** before the first test.
- **`write-typescript`** before the first line of any TypeScript or TSX.

## Missing plugins

The six plugins ship separately, so a skill named here or inside another may not be installed, under any plugin prefix.
Don't try to load it; decide yourself what it would have settled.
At the end of a project or another sizeable job, hold the calls you made against this map and give in one report line those that could change the result, each a proposed decision (`setup-python`, in `structure-app`, not installed: …); a small job needs none of this.

- `design-project`: `design-interface`, `design-pipeline`
- `develop-plugin`: `review-plugin`, `write-plugin`
- `manage-project`: `build-project`, `choose-model`, `maintain-project`, `plan-project`, `review-project`, `secure-project`, `use-git`, `work-alone`, `write-markdown`
- `run-project`: `deploy-project`, `run-unattended`, `send-messages`, `store-data`
- `structure-app`: `setup-python`, `structure-python`, `write-entry-points`
- `write-code`: `be-functional`, `be-oop`, `use-polars`, `write-python`, `write-sql`, `write-tests`, `write-typescript`
