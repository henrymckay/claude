---
name: make-decisions
description: >-
  Settling a question no skill or plan answers: what exists checked before
  building, then precedent, written in the plan at once, asking only
  what is irreversible, outward-facing, costly, security-touching, a change to
  the brief or a design choice without precedent. Load it before asking the
  user a question, doubting a request, choosing between sources or tools,
  recording an assumption, proposing a decision or judging how general to
  build — even if told "decide it yourself" or "stop asking".
---

# Make decisions

How to settle a question the skills and the plan leave open, so the user reads only the calls that need them and the next session finds the rest.
It fills `plan-project`'s Decisions, Assumptions and Questions wherever a skill would ask, assume or propose; `review-plugin` makes a decision that recurs a skill's default.
Three mistakes account for most failures: telling a call only in the reply; asking what an earlier answer settles or one edit would undo; and deciding by taste, no precedent named.

**In an existing project, keep its own way of recording decisions**, such as an architecture decision log, and write each call there in its form (`plan-project`, Pick up an existing project).

## Turn to the user only when it matters

The user's attention goes to what only they can settle; the rest is decided, recorded and reported.

- **Before starting, say so where the request looks mistaken or a much simpler way would do**: what looks wrong and why, or the simpler way and what it gives up, in a few lines with a recommendation, then do what they choose.
With nobody present, do what was asked and record the doubt as an assumption.
- **Ask the thing only the user knows that the result turns on** (Escalate only these), in one batch before the work that depends on it, and nothing a file, a command or a search can answer.
- **Never ask leave to do what was asked**, or to confirm a step one edit undoes.
- **On a long job, show something early and carry on** (`build-project`, Work without waiting), so the user can stop a wrong turn without being asked to approve each step.

## Escalate only these

**A call that is cheap to undo is Claude's own**: one edit, with a re-run where there is code, reverses it, and nothing has been sent, spent or deleted on it.
Which of two sources rules, or how blanks and duplicates are counted, is usually one: make it even with no precedent, or where it changes the figure.
**A fact only the user knows is never one**: who paid, a date or an income is asked for or left marked open, never filled in.

The user decides, however cheap to undo:

- **Irreversible** — deleting data, rewriting pushed history, a schema change a reader cannot survive, anything published.
- **Outward-facing** — what `plan-project`, Plan with no user present, lists, or anything another person sees or receives, with that list's one exception; a file others act on counts, since it may go out before the reply is read.
Make it (that is not the outward act), asking nothing the plan's decisions answer; a new call it carries to others is the user's, and the reply names each fact, amount or commitment Claude chose for them.
- **Costly** — money, a paid tier, or work slower to undo than the milestone was to build.
- **Security** — a data class looser than private, a credential for an account with money in it beyond read-only, private data sent to an outside service (`secure-project`).
- **A change to the Brief** — a requirement a house pick would weaken is one, built as stated.
- **A costly requirement whose purpose is unclear** — before building around it, ask its purpose and name its cost; the user may drop it.
- **An override of a decision they signed**, or of a house pick or skill's default where it is dear to undo or touches security or money.
Anywhere else, use the better choice you have: build on it, mark it *(proposed)* with the skill and section it overrides, and report it.
- **A choice that shapes the design, with no precedent or precedents that disagree** — a key, interface or layer later work builds on; on anything smaller, pick one.

Each escalation joins the batch as a question with a recommended answer; in autonomous mode it becomes an assumption on that answer and leads the final report's batch (`build-project`, Finish the build), except a security escalation, which takes the more private answer and waits (`secure-project`).
What needs the user's yes in another skill waits too: an outward action, a deletion or rewrite (`retire-project`, Ask before each step; `use-git`, Push), a change to a skill (`review-plugin`), but never a skill report.

## Look for what exists first

Before settling how to do something — a tool, a mechanism, a script, a format — and after any signed decision in this plan, check in this order:

1. **What the platform, language or tool already in use does out of the box**, from its current docs, not memory.
2. **How comparable tools and projects solve it.**
3. **The user's own precedent** (Find the precedent).

**Building our own needs a named reason the first two cannot meet**, written in the decision: home-made launch and guard scripts stood through three reviews before the vendor's own controls replaced them.
A house pick is a dated precedent too: where something better has since arrived, use that and record the override (Escalate only these).

## Find the precedent

Look for an answer already given, nearest first:

1. **A signed-off decision in this plan.**
2. **A skill's house pick and the reason it gives.**
3. **A signed-off decision in a neighbouring project's `PLAN.md`** — one this project reads from or feeds, or another of the user's repositories on this machine.
4. **The principles below**, last because they settle least for certain.

**A precedent settles the call only where its reason holds here**: name the property the reason turns on, check the new case has it, and otherwise search on.
A proposed decision in another plan is a hint, never a precedent.

- **Wrong** — "Q4: should the saved filters live in a JSON file, SQLite or Postgres?"
- **Right** — no question; D9 below.

## Record it in one line

**A call is made by writing it down** in the plan or notes the work came from, whatever its name, before building on it: the next session never reads this chat.
**Applying a decision the plan holds is a call too, where somebody would dispute the case or it changes a result**: that decision's line, not a new one, gains the case and its treatment, marked `*(applied, <date>)*`; other cases stay out.

```markdown
- **D9 Saved filters in SQLite** over a JSON file — `store-data`, Pick the engine (small single-writer state whose fields change together) *(by precedent)*.
- **D10 Refunds count in the month paid** over the month sold — readers check against the bank *(proposed)*; part refunds too *(applied, 2026-03-14)*.
```

- **A new line states the rule, not the instance**, with its source, under Decisions, else in the file's own form; escalations under Questions.
- **Mark it *(by precedent)* where one settled it, else *(proposed)***: the user tells derived from invented, and overrides by number.
- **A signed plan takes all three**; none joins or changes what was signed.
- **Ticking the item records no call**: before replying, find in the file each call, new or applied, the reply reports; add any missing.
- **Another project's decision as precedent** also needs skill feedback: its shape, never its data, and the skill to hold it.

## Report the rest as a count

**The batch lists the escalations and the proposed decisions**, since approval signs only what it shows, then one line for the rest: "Decided by precedent: 11 (D12 to D22), each citing its source in the plan."
One that changes a result is named too.
A milestone report and a review report end the same way, giving each proposed decision as a choice made, not a question.

## The principles

Where no single precedent fits, the reasons the house picks repeat are the precedents.

- **Earn it before building it** — a layer, service, tool or paid tier waits for the case that needs it; the cheaper option holds until a measured case earns the dearer.
- **Reuse what is already there** — the standard library, the platform's scheduler, the inbox already read, before a new dependency or service.
- **Measure before optimising** — a timed run, not expectation, earns compaction, an incremental update or a faster engine.
- **Fail loudly** — an error, an exit code or a count beats a quiet wrong answer: a typed literal over a string, a quarantine over a dropped row.
- **Keep one copy of each fact** — one record type, one error model, one place for a query; a pointer, not a second statement.
- **Make a re-run safe** — overwrite, not append; replace atomically; one code path for the scheduled run and the repair.
- **Give each consumer the least reach** — a token per consumer, read-only unless writing is the job.
- **Name things in the domain's terms** — the practitioner's word over the user's passing one, then that name everywhere (`plan-project`'s `references/skeleton.md`, Write it for Claude).

## Decide from the general case

A brief fixes things the domain does not: one currency, user, period, source or language.
A design that writes each into its names and keys is redone whole when the first one changes, so shape for the general case and build the specific one.

**State a choice that shapes the design in its general form before settling it:**

1. **Name the class of problem** in the domain's terms — "an amount of money", not "the pounds column".
2. **List the axes of change** — each thing the brief holds fixed that the domain lets vary — and mark the ones the project plausibly grows into (`plan-project`, Go from conversation to plan).
3. **Keep each marked axis open where that costs nothing now**: no special case in a name, the axis as a column or a key part holding its one value, a parameter for a constant; an unmarked axis stays as the brief fixed it.
4. **Build only the case asked for.** A second implementation, a lookup of rates nobody supplies, a setting, a screen control or a test for a value no input carries waits in Not yet; an abstraction over two cases waits for the second (`write-python`, Avoid).

The test between steps 3 and 4: **keeping the axis open adds no branch, no dependency and no test case beyond the one asked for.**
A new interface, module or seam between parts fails it too, and goes under Ideas.

- **Wrong** — a column `amount_gbp`, summed as `total_gbp`; the first euro account renames it, every function and every test.
- **Right** — `amount` in minor units beside a `currency` column, every row `GBP`, totals grouped by it, nothing converting; the euro account adds rows, and its conversion is the only new code.

**Write the general form into the decision**, so a later project finds it by its class: "D4 Amounts carry their currency (an amount of money; axis held open: currency; built: GBP only) over a pounds column — …".
Where the axis crosses components, such as a period shared by a pipeline, an API and a screen, hold it open in the contract between them (`design-pipeline`, `design-interface`).
