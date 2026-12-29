---
name: choose-model
description: >-
  How to pick the model, effort and mode for each stage of work, with an eye
  on cost — the ladder (Opus to plan and review, Sonnet to build, Haiku to
  grade), what to hand a subagent and what to keep in the session, a ledger of
  what each cost, and current prices. Load it before spawning a subagent or
  starting a stage of work. Use whenever asked which model to use or what a
  build cost — even if the user just says "this is expensive" or "use a
  cheaper model".
---

# Choose the model

Which model, effort and mode each stage of work runs on, chosen for the stage, not left at whatever the session started with.
The preset agents in `agents/` carry their own; this skill covers every other stage, and handing work over.
Three mistakes waste most: every stage on the largest model, a plan or a review on the cheapest, and a subagent for work small enough to do in the session.

**In an existing project, ask first.** Where a repo already pins a model in its settings, check with the user whether to keep it or apply the ladder, and prefer the ladder unless they choose to keep theirs.

## The ladder

**A stage with a preset agent runs on what its file sets**: `plan-checker`, `builder`, `reviewer` and `evaluator` here, and `maintain-plugin`'s for work on skills.

| Any other stage | Model | Effort | Why |
|---|---|---|---|
| Planning, ruling on a challenge | `opus` (`fable` for the hardest design) | high | One wrong call is rebuilt across every milestone; the cost is paid once |
| Cold reads, gap probes, stand-alone web research | `sonnet` | medium | Many run, each returning conclusions; a plan's own research stays with the planning, which it shapes |
| Trigger tests | the building model, `sonnet` | medium | A skill that fires for a stronger model can stay silent there |
| Graders and hooks | `haiku` | low | A yes/no over a short text, run every turn or case |

A stage earns one rung up, through the Agent tool's `model`, by failing its gate repeatedly on the cheaper one, recorded under Decisions with that gate; planning and review never earn a rung down.

## Set the model from inside Claude

- **A subagent runs on the first set** of the Agent tool's `model` (`sonnet`, `opus`, `haiku`, `fable`), its agent's file, `CLAUDE_CODE_SUBAGENT_MODEL` and the session's model; its effort is the tool's, then its file's, with `CLAUDE_CODE_EFFORT_LEVEL` above both (docs, sub-agents, 2026-12-29).
- **A skill's frontmatter sets the turn's effort, not its model**: the docs have a `model` there hold only for a turn the user starts with `/<skill>`, not one where Claude loads it (docs, skills, 2026-12-29), and in measured runs, headless and interactive, it changed only what the session was *told*, while its default served every message (2.1.322).
A forking skill (`context: fork`) applies both, to a subagent that sees none of the conversation.
- **That effort outranks the Agent tool's for the rest of the turn**, inside a subagent too: a review started at `high` that loaded `build-project`, then set to `medium`, ran 157 of its 184 responses at `medium` (2.1.325).
So a skill names an effort only to raise it, and even `high` lowers a session set above it; a role's effort goes in its agent's file, a lower rung in the Agent tool's `effort`.
- **`opusplan` is the session mode when no project skill is driving**: Opus in plan mode, Sonnet once the plan is approved.
- **The background model runs hooks and prompt-type checks**; where a hook needs a specific one, pin it with `ANTHROPIC_DEFAULT_HAIKU_MODEL` in `settings.json`'s `env` block.

## Hold a stage on its model

A session cannot tell which model serves it, so never trust the reported model, a skill's frontmatter or the user's `/model` to hold a stage: hand it to a subagent, unless it is small.

**Small work stays in the session**, since handing it over costs more for the same result: the short plan for a fix or a small change (`plan-project`, When to plan) and a build on `build-project`'s small path (Pick the path).
So does the plan of a session that started on Opus (`plan-project`, Go from conversation to plan).
A review never stays, since its worth is a fresh reader.

**Everything else is handed over**, the main session keeping only the questions, the sign-off, a stop and the report, so its model is paid for a few messages:

- **Start a preset agent by its scoped name** (`manage-project:reviewer`) without the Agent tool's `model` or `effort`, since either overrides its file.
For a stage without one, set both from the ladder; where preset agents cannot be started, give a general subagent the file's text, model, effort and skills.
- **Run it in the foreground**, with `run_in_background: false` where the tool offers it, since the default is the background: a build one milestone at a time, a review whole, a plan's gathering, research and draft.
- **Never end a turn while it is running, above all in a headless run**: after the last turn `claude -p` waits ten idle minutes for background work, then drops the partial result, so a milestone is cut off and repeated (docs, headless).
`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` waits indefinitely, and `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` keeps subagents in the foreground but removes background commands too: backstops, not substitutes.
An interactive session cannot wait while fork mode is on, the default (`CLAUDE_CODE_FORK_SUBAGENT=0` turns it off): report, tick and build nothing on the stage until its notification arrives.
- **Brief it with** the repo, the unit of work, the stage's skill by name and the user's words verbatim, since it sees none of the conversation; tell a general subagent to do the work itself, or it hands the stage on again.
- **Start every agent from the main session** — an evaluator, a cold read, research fanned out, `/code-review` or another command that starts reviewers: Claude Code allows three layers of subagents by default, but a cloud session sets `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=1`, which withholds the Agent tool from them all (docs, sub-agents; seen 2026-11-23).
The brief says to return before those steps; the main session runs them and sees what they find fixed (`build-project`, Hand each milestone to a subagent; `review-project`, Fix), and only then is the stage done.
- **Check what comes back against the repo** — the suite, the commits, the plan's headings — before relaying it or handing over more; a failed gate is reported in the same register as a passed one.

## Spend tokens well within a stage

Every request re-sends the whole conversation, at the cache-read price while the cache is warm and full price after, so a bill follows the context carried more than the output: caching was three quarters or more of each milestone's dollars in one build (2026-11-18, four milestones, Sonnet).

- **Delegate what would flood the context, and nothing smaller**: a fresh subagent returns a summary of long reading or research; a lookup of a few calls is cheaper inline.
- **Brief a fresh subagent rather than fork a long session**: a fork carries the whole conversation on every turn.
- **Cap output at its source**: a count, a tail, a filter or part of a file, never a whole log or page to skim.
- **Mind the cache's lifetime**: a write costs 1.25 times the input price for five minutes or twice for an hour; a subscription's main conversation gets the hour, subagents five minutes (docs, prompt-caching, 2026-12-29), and the first request after a longer gap pays full price.
- **End a long stage before its context is mostly stale tool output**, its state written down as each milestone or task ends: `PLAN.md` and the commits for a build, memory for facts that outlast the project, never both.

## Record what a stage cost

**Add to the project's `costs.csv` as each stage closes**, a row per stage and model, so the ladder is judged on evidence: the plan, each milestone, each evaluator and review, and last the main session.
**Total it with `scripts/costs.py`, never by hand**, in the project's directory, whose newest session it reads, once the subagent returns: `uv run --script <base>/scripts/costs.py --agent <id> --stage M2 --no-header >> costs.csv`, `<base>` being this skill's directory and the id coming from the Agent tool's result.

- **`--agent session`** totals the main session's own messages, no `--agent` every stage at once, and leaving out `--no-header` prints a new ledger's header.
- **An agent the main session started gets its own row**, an evaluator included; one a subagent started counts in that subagent's, and a restarted one wherever its file lies, so an interrupted build still totals.
- **The columns**, alphabetical as `store-data` keeps a stored table: `agents`, `cache_read`, `cache_write`, `dollars` (list price, from Know the prices), `effort`, `input`, `model`, `output`, `session`, `stage`, `started`, `wall_minutes`.
A ledger with rows no transcript backs, such as an eval's own total, adds `source` after `session`, saying where each figure came from; the script does not print it, so fill it into the script's rows too.
- **A row at more than one effort** shows each with its count (`medium:157/high:27`): report the stage as off its rung and find the skill load that moved it.
- **The script reads the session transcript and its `subagents/` folder**, where each response's `model`, `effort` and `usage` are the only evidence a stage ran where the ladder puts it.
It counts each response once, as `scripts/test_costs.py` pins, where a hand sum counts every content block.
The format changes between releases, so check the fields it reads where a total looks wrong; on four real sessions its dollars came within 6% of Claude Code's own total, which also counts the background model's calls (2.1.325).
- **Any Python from 3.12 runs it** where `uv` is absent.

**Report it in the terms the user pays in**: on a subscription, its share of the plan's allowance (`/usage`), list-price dollars only a proxy; on the API, dollars.

## Leave to the user

`/model`, `/effort`, `/fast` and `/compact` are the user's; a skill may ask for one in its report ("set `/effort high` before the next plan", "compact before the build, now the plan is approved") but never assumes it was done.
`/fast` keeps the model and its quality, runs up to 2.5 times faster and bills at twice the rate, on Opus and Fable only: for a user waiting on an interactive session, never for background work.
Opus 5.5 and later start at `medium` and ignore `effortLevel` in user settings, so a session's effort is what `/effort` sets.

## Know the prices

Per million tokens on the API, read from platform.claude.com/docs/en/about-claude/pricing on 2026-12-29:

| Model | Input | Output | Cache read |
|---|---|---|---|
| Fable 5.2 (`fable`) | $8 | $40 | $0.20 |
| Opus 5.6 (`opus`) | $4 | $20 | $0.20 |
| Sonnet 5.6 (`sonnet`) | $2 | $10 | $0.10 |
| Haiku 5.5 (`haiku`), prompts to 100k | $0.10 | $0.50 | $0.01 |

The `fable` alias resolves to the current Fable, so a session pinned to an older full model ID pays more for less; a subscription shares its allowance across models, so the ladder stretches it rather than the bill.
Check the prices against the current pricing page before quoting them; a release moves them, and `scripts/costs.py` holds the same table, changed with this one.
