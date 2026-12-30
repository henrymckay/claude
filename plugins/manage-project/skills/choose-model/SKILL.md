---
name: choose-model
description: >-
  Who does each piece of work, on which model and effort, and what it may
  cost — the session itself unless an agent clearly pays, more effort for a
  judgement, a brief with no theory in it, a check on what returns, an
  estimate before the spend, a limit held to and a ledger per stage. Load it
  before handing work to an agent, choosing a model or effort, estimating or
  reporting a cost, or when the user sets a cost limit — even if they just say
  "this is expensive" or "use a cheaper model".
---

# Choose the model

Who does a piece of work, on which model and at what effort, how it is briefed and checked, and what it may cost: decided here and nowhere else, so a stronger model or a harder job means one edit.
Other skills say only which piece of work it is; no skill or agent file sets a model or an effort.
Three mistakes waste most: handing over work the session would do better itself, a hard judgement run below the model or effort the user set, and money spent before anyone said what it would cost.

**Every model, effort, tool and price named here is a dated default, never a ceiling**: where a stronger model or a built-in feature has arrived, use it and say so.
Two things stay fixed: nothing but simple, easily checked work runs below what the user set for the session, and a cost limit the user set is never passed.

**In an existing project, keep what it pins.** A model or effort in the repo's settings is its owner's choice: work to it, and say so where the work in hand merits more.

## Do the work in the session

**The session does the work itself unless one of these holds**, since each hand-over drops context twice, once in the brief and once in the summary that returns:

- **The parts are independent and touch different files**, so they can run side by side.
- **The reading would flood the session** — a long log, many files, wide research — and only the conclusion is needed.
- **A fresh judge is needed**: a plan's challenge, a review, a page judged by someone who did not make it. A review never stays in the session that made the work, since its worth is a reader who has not seen the reasoning.
- **The job is simple and easily checked** — a listing, a format change, a test run, a yes or no over a short text — so a cheaper model will do.

Work whose steps build on each other stays in one session: a plan with its research, which shapes it, and a build whose milestones share what the last one learned.
With native subagents Claude Code fell from 83% to 59% on bounded coding tasks and rose from 7% to 21% only on long ones, at 1.4 to 3.3 times the tokens (arXiv 2610.10263); gains come where work splits up, losses where it is sequential (arXiv 2512.08296).

## Pick the model and effort

- **The session's model and effort are the user's choice and the floor.** An agent started with neither set runs on both (Set them from inside Claude), the default for all but a judgement.
- **A judgement runs on the session's model or a stronger one, at `xhigh` or above**: planning, design, a hard bug, a review, a plan's challenge, an edit to a skill.
Pass that in the call that starts the agent, since the session may be on less and the Agent tool sets an effort only when a skill names one: `effort: xhigh`, unless the session is already higher (`$CLAUDE_EFFORT` in Bash), and `model: opus` where it is on a lesser model (2026-12-30).
- **The most capable model at its highest effort is for a call that is dear and hard to undo**: a plan's challenge before a long build, an outside review, a call on security or money.
Its cost goes in the estimate, never a reason to judge on less in silence.
**With nobody present, use it only where the user has said yes to it**, else the session's own: on some plans and seats Fable bills to usage credits, not the allowance, and a `claude -p` run "bills it without asking" (docs, model-config, 2026-12-30).
- **A cheaper model only for work that is simple and easily checked**, and never for a judgement.
Where it fails its check twice, the work comes back to the session's model, recorded with that check under Decisions.
- **The session cannot change its own model or raise its own effort.** Where the work in hand merits more than the session has, say so once, naming it ("`xhigh` in the `/effort` slider before the plan": `s` there keeps it to this session, while a level typed after the command becomes that model's default), and carry on; with nobody present, give the hardest judgement to a fresh agent, set as above.
- **A test of whether a skill fires, or of what plain Claude does, runs on the user's everyday model and effort**, the ones their sessions start on (this session's, unless they name another), never a stronger one, since a skill that fires for a stronger model can stay silent there.

Today's names, to check before relying on them (code.claude.com/docs/en/model-config, read 2026-12-30): `fable` is the most capable, "for your hardest and longest-running tasks"; `opus` is the recommended start for complex work; `sonnet` suits lighter, well-scoped tasks and `haiku` simple ones.
Efforts run `low`, `medium`, `high`, `xhigh`, `max`; `max` "is prone to overthinking".

## Hand work over

- **Pick the lightest thing that fits** (code.claude.com/docs/en/agents):
  - a preset agent, by its scoped name (`manage-project:reviewer`), whose file carries the role's brief, tools and skills; where it cannot be started, give a general agent the file's text and skills;
  - `Explore` for a read-only search and `Plan` for a design, both started without `CLAUDE.md`;
  - `/batch` for one change across many files, split over 5 to 30 worktrees;
  - a dynamic workflow where the job outgrows a handful of agents or findings need cross-checking, tried on a small slice first, since one run can cost many sessions;
  - agent teams only where workers must talk to each other: experimental, off by default, about seven times the tokens.
- **Write the brief for a capable stranger**, since the agent sees none of the conversation: the goal, the limits (what it may not touch or spend), what was observed, with paths and the user's words verbatim, the skills to load by name, and what to return.
Never your theory of the answer: an agent handed a hypothesis tends to return it confirmed.
Tell a general agent to do the work itself, or it hands the job on again.
- **Run it in the foreground**, with `run_in_background: false` where the tool offers it; in the background, the default, only while a person is present and there is other work or relaying to do.
- **Never end a turn while it is running, above all in a headless run**: after the last turn `claude -p` waits ten idle minutes for background work, then drops the partial result (docs, headless).
`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` waits indefinitely, and `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` keeps subagents in the foreground but removes background commands too: backstops, not substitutes.
An interactive session cannot wait while fork mode is on, the default (`CLAUDE_CODE_FORK_SUBAGENT=0` turns it off): until the notification arrives, report, tick and build nothing on the work.
- **Start every agent from the main session** — a judge, a cold read, research fanned out, `/code-review` or another command that starts reviewers: Claude Code allows three layers of subagents by default (docs, sub-agents), but a cloud session was seen to set `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=1`, which withholds the Agent tool from them all (2026-11-23).
A brief says to return before such a step; the main session runs it and sees what it finds fixed before the work is done (`build-project`, Gate it; `review-project`, Fix).
- **What returns is a claim until you have checked it** against the repo — the suite, the commits, the plan's headings — before relaying it or building on it; a failed gate is reported in the same register as a passed one.

## Say what it will cost, and hold to the limit

- **Give an estimate before sizeable work starts**, with the plan's batch or in the first reply: each stage's cost, from this project's `costs.csv` or a like one's, else from what will be read and written at today's prices; and what would double it.
Give it in the terms the user pays in: on a subscription, the share of the plan's allowance (`/usage`), with list-price dollars only as a proxy; on the API, dollars.
- **A limit the user sets is fixed.** Check spend as each stage closes and before any step that could pass the limit; stop at a clean commit before passing it, and report what is done, what is left and what the rest would cost.
Never raise it, split the work to get under it or leave a check out to fit; those are the user's choices.
- **Check it with one command**: `uv run --script <base>/scripts/costs.py --limit <dollars>` prints which transcript it read and the spend so far, and exits 1 once the limit is reached, 3 where it found nothing to read, which is no pass; `<base>` is this skill's directory, and a job that spans sessions takes off what `costs.csv` already holds; it prices an older pinned model at the current one's rates, so there the figure may be low.
- **With no limit set, the estimate is what you report against**: say so as soon as spend passes it, and why.
- **A headless run takes `--max-budget-usd` as its backstop**, which spend can pass, so leave headroom; a cloud session has no spend cap, so there the check above is the only brake.

## Set them from inside Claude

- **A subagent runs on the first set** of the Agent tool's `model` (`sonnet`, `opus`, `haiku`, `fable`), its agent's file, `CLAUDE_CODE_SUBAGENT_MODEL` and the session's model; its effort is the tool's, then its file's, with `CLAUDE_CODE_EFFORT_LEVEL` above both (docs, sub-agents, 2026-12-30).
- **Pass an effort whenever you pass another model**: the session's level carries over only to its own model, and on another an agent starts at that model's default (docs, model-config).
- **A skill's frontmatter sets the turn's effort, not its model**: a `model` there holds only for a turn the user starts with `/<skill>` (docs, skills, 2026-12-30), and in measured runs it changed only what the session was *told* (2.1.322).
A forking skill (`context: fork`) applies both, to a subagent that sees none of the conversation.
- **That effort outranks the Agent tool's for the rest of the turn**, inside a subagent too: a review started at `high` that loaded a skill set to `medium` ran 157 of its 184 responses at `medium` (2.1.325).
So no skill names an effort: even `high` lowers a session set above it.
- **The background model runs hooks and prompt-type checks**; `ANTHROPIC_DEFAULT_HAIKU_MODEL` in `settings.json`'s `env` block pins it, and moves the `haiku` alias with it.

## Spend tokens well within a stage

Every request re-sends the whole conversation, at the cache-read price while the cache is warm and full price after, so a bill follows the context carried more than the output: caching was three quarters or more of each milestone's dollars in one build (2026-11-18, four milestones on Sonnet).

- **Brief a fresh subagent rather than fork a long session**: a fork carries the whole conversation on every turn.
- **Cap output at its source**: a count, a tail, a filter or part of a file, never a whole log or page to skim.
- **Mind the cache's lifetime**: a write costs 1.25 times the input price for five minutes or twice for an hour; a subscription's main conversation gets the hour, subagents five minutes (docs, prompt-caching, 2026-12-30), and the first request after a longer gap pays in full.
- **End a long stage before its context is mostly stale tool output**, its state written down as each milestone or task ends: `PLAN.md` and the commits for a build, memory for facts that outlast the project, never both.

## Record what a stage cost

**Use what Claude Code has first**: `/usage`, which the user runs, for the session's cost and its share of the allowance, and Anthropic's `session-report` plugin, where installed, for tokens, cache use, subagents and the dearest prompts.
**`scripts/costs.py` is for what neither gives: the rows of a project's `costs.csv`, one per stage and model**, added as each stage closes so the next estimate rests on evidence: the plan, each milestone, each judge and review, and last the main session.
Total it with the script, never by hand; it reads the running session (`CLAUDE_CODE_SESSION_ID`), or the directory's newest where that is unset: `uv run --script <base>/scripts/costs.py --agent <id> --stage M2 --no-header >> costs.csv`, the id coming from the Agent tool's result.

- **`--agent session`** totals the main session's own messages, which is also a small job's one-line figure, no `--agent` every stage at once, and leaving out `--no-header` prints a new ledger's header.
- **An agent the main session started gets its own row**, a judge included; one a subagent started counts in that subagent's, and a restarted one wherever its file lies, so an interrupted build still totals.
A build done in the session has one `session` row for all its milestones, since the script cannot split it.
- **The columns**, alphabetical as `store-data` keeps a stored table: `agents`, `cache_read`, `cache_write`, `dollars` (list price, from Know the prices), `effort`, `input`, `model`, `output`, `session`, `stage`, `started`, `wall_minutes`.
A ledger with rows no transcript backs, such as an eval's own total, adds `source` after `session`, saying where each figure came from; the script does not print it, so fill it into the script's rows too.
- **The transcript, not what a session is told, shows what served a stage**: the script reads each response's `model`, `effort` and `usage` from the session transcript and its `subagents/` folder.
A row at more than one effort shows each with its count (`medium:157/high:27`): report it, and find the skill load that moved it.
- **It counts each response once**, as `scripts/test_costs.py` pins, where a hand sum counts every content block.
The format changes between releases, so check the fields it reads where a total looks wrong; on four real sessions its dollars came within 6% of Claude Code's own total, which also counts the background model's calls (2.1.325).
- **Any Python from 3.12 runs it** where `uv` is absent.

## Leave to the user

`/model`, `/effort`, `/fast` and `/compact` are the user's; a skill may ask for one in its report ("compact before the build, now the plan is approved") but never assumes it was done.
`/fast` keeps the model and its quality, runs up to 2.5 times faster and bills at twice the rate, to usage credits on a subscription, on Fable 5.2 and Opus 5.5 but not Opus 5.6 (docs, fast-mode, 2026-12-30): for a user waiting on an interactive session, never for background work.
`opusplan` plans on Opus and builds on Sonnet: the user's to pick, never suggested for a build where a mistake is dear.
Current models start at `medium` and ignore a plain `effortLevel` in user settings, so a session's effort is what `--effort` or `/effort` sets, else the level last saved for that model.

## Know the prices

Dollars per million tokens on the API, read from platform.claude.com/docs/en/about-claude/pricing on 2026-12-30:

| Model | Input | Output | Cache read |
|---|---|---|---|
| Fable 5.2 (`fable`) | 8 | 40 | 0.20 |
| Opus 5.6 (`opus`) | 4 | 20 | 0.20 |
| Sonnet 5.6 (`sonnet`) | 2 | 10 | 0.10 |
| Haiku 5.5 (`haiku`), prompts to 100k | 0.10 | 0.50 | 0.01 |

The `fable` alias resolves to the current Fable, so a session pinned to an older full model ID pays more for less; on a subscription a dearer model uses the shared allowance faster, or bills to usage credits (Pick the model and effort).
Check the prices against the current pricing page before quoting them; a release moves them, and `scripts/costs.py` holds the same table, changed with this one.
