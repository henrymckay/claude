---
name: write-skills
description: >-
  House conventions for writing or changing a Claude Code skill — the section
  that owns a rule, its map, its size, comparing old with new, its name, a
  description that fires on an observable moment, the opening, rules stated
  once with an observable why, house picks, general examples, a control run
  and references. Load it before the first edit to a SKILL.md, its references
  or a skill description — even if the user just says "make a skill" or "fix
  this skill's description".
---

# Write skills

House conventions that keep a library's skills consistent, whether a skill is new or being changed.
They layer on `write-markdown` (the prose); `review-plugin` runs the work around an edit — the issue, the tests, who edits and who judges — and sweeps a whole repo against them.
Anthropic's `skill-creator` plugin, if installed, runs the draft, test and iterate loop and tunes a description against queries that should and should not trigger it; without it, run the control in Leave out what Claude does unprompted by hand and check triggering with the plugin's trigger suite (`review-plugin`).
Three mistakes account for most weak skills: a description never reconciled with the body that shipped, a rule stated in two places that then drift apart, and a why that names the rule's purpose rather than something a reader could watch happen.

**In an existing project, ask first.** Where a skill or repo already has an established style, check with the user whether to match it or apply this skill, and prefer this skill unless they choose to match.

**Beside another authoring plugin, this skill sets what a skill says and theirs set how it is made.** With `skill-creator`, `plugin-dev` or `superpowers` loaded too, use their loops, scaffolds and validators; where their advice on content differs — a description in the third person, of trigger phrases only, or about 100 insistent words; rules as prohibition tables or capitalised laws — follow this skill, unless the user names the other plugin's conventions.
Skills written half to one set and half to the other read as drift at the next sweep, and each pass rewrites the other's half.

## Change a skill

A skill patched one line per incident grows until the rule that matters is hard to find: one library's skills went from 10,900 words to 27,000 that way.

1. **Pick the one section that owns the rule**, from the skill's map (Keep a map) or, without one, its headings.
   Where two sections could own it, the map is wrong, so settle that first; where none does, the rule may belong to another skill or to none, and a new skill is the last resort, since it is one more trigger to miss.
2. **List the rules you are about to touch**: what each tells Claude to do, every exception, condition and number it carries, and its reason.
3. **Edit the section as a whole**, merging the rule with what is there, never adding a line at the end, which is how a section comes to say one thing twice.
4. **Compare old with new, rule by rule**, against the old file (`git show HEAD:<path>`) and not from memory: mark each rule kept, moved, merged, reworded or dropped, and put back any exception that went missing.
   A text short enough to read at once, such as a start-up line, is compared whole.
   Where `review-plugin` runs the edit, its rule keeper does this instead of the editor.
   - **Drop a rule only when it is a duplicate, is out of date, or a test shows it makes no difference or does harm**; neither "no test covers it" nor "Claude would do it anyway" is a reason.
   A rule you doubt that no case reaches stays, and is named as untested in step 6.
   - **General advice never goes in, and comes out untested only when the user asked for a shorter skill**, where it goes first: "take care" names no choice, number, exception or trap; a line with any detail of its own is a rule.
   In any other edit, a review or a sweep included, it stays, listed with the untested rules.
   - **Where two rules contradict, say which one stands** and take the other out; that is not a lost rule.
5. **Bring the map, the description and every pointer into line** (Keep cross-references live).
6. **Say what you dropped, which doubted rules and general advice stay untested, and which requested lines you left out, each with its reason**, so the user can put one back or cut one.

## Keep a map

`MAP.md` beside a `SKILL.md` says what each section is for, so an edit lands where its rule belongs.
It is read only when the skill is edited, so it costs an ordinary session nothing.

```markdown
# Map of <skill>

<What the skill is for, and the moment it loads.> Limit: <n> words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
```

- **One row per section**, then one per reference file.
- **Adds** is what Claude does differently because the section is there, in 20 words or fewer, never what the section is about; a section with nothing to put there is one to cut, once each line in it may go (Change a skill, step 4).
- **Tests** names the cases that check the section, or says "untested".
- **Change the row in the commit that changes the section**, or the map sends the next edit to the wrong place.
- **A library that keeps maps gets one with each new skill**; a repo that keeps none gets none unasked.

## Keep it to size

- **Hold a `SKILL.md` to about 3,000 words, with what matters most first**: after a compaction Claude gets back only the first 5,000 tokens of each skill it loaded (Claude Code docs, 2026-12).
- **Below the limit, cut words and keep every rule in the one file**, since an exception moved to a reference is read after the mistake it prevents.
- **Past the limit, move detail to a reference** — long mechanics, a rare case, a worked trap — behind a line saying when to read it.
- **Put a role's model, effort, tools and preloaded skills in the plugin's `agents/<role>.md`**, which Claude Code applies, where a skill can only ask.
- **Never cut a rule or an exception to meet a number**, one the user names included: stop short, and say by how much and what would have to go.

## Choose what goes in

- **Leave out what Claude does unprompted.** Before a rule goes in, ask whether Claude would follow it with no skill loaded — pure functions, no bare `except`, atomic commits — and leave it out if so; it spends the attention that the corrections, house picks and non-obvious traps needed, and it reads as reasonable advice, so word counts never catch it.
It never takes a rule out: one the skill already holds goes only as Change a skill, step 4, allows.
A choice only the owner could have made goes in without a test, since no run would guess it.
Where the answer is in doubt, no real run has shown the failure and a control is cheap, settle it with one: give a fresh subagent the case with the rule left out, three times, since a failure that comes one run in three passes a single run, and add the rule only if a control gets it wrong.
A failure seen in real work outranks a clean control, which runs without the load that caused it.
- **State each rule exactly once**, in this skill and across its neighbours: grep them before adding one, and if one already says it, extend that.
A rule stated twice drifts as soon as one copy is edited, and a reader who meets both wonders whether they differ.
- **Generalise a rule that answers one incident.** It arrives in that project's terms; restate it so a reader from any domain would apply it.
- **Keep examples general.** An example drawn from the project that prompted a rule teaches its domain along with the rule; use the smallest example that shows the rule, from a domain any reader knows.
- **Name the pick, the alternative and the case that earns it.** "Use `functools.partial`; `toolz.curry` composes more freely but ships no type hints, so pyright loses the function's type — reach for it only where that cost is paid knowingly."
A non-default stays mentioned without becoming the default, and the reader knows what reaching for it costs.
- **Say when to deviate.** A skill is a set of defaults: a `PLAN.md` decision the user signed off overrides one.
A measurement or the current docs do too once recorded there as a proposed decision and raised: with the user present it waits for their answer, and with nobody present it is built on and left proposed, so Claude deviates openly rather than silently or never.
- **Ship a script when runs keep writing the same one.** Put it in the skill's `scripts/` and point at it, since each rewrite is a fresh chance to get it wrong.
- **Run what the skill claims.** Pass every code block through the language's formatter and linter (for Python, `uvx ruff@latest format --diff` and `uvx ruff@latest check`), and run every library claim in a throwaway script against the current release (for Python, a PEP 723 script under `uv run`), naming the version in the commit message.
Reading passes examples the linter fails and claims the library contradicts.

## Word each rule

- **Make the why an observable consequence.** "Define `__all__` to make the API explicit" gives a purpose nobody can check; "mark a re-export with a redundant alias, or the linter reads it as an unused import" says what happens, and a reader can watch it happen.
A purpose-only why gets applied by feel and drifts; write the rule so that following and breaking it look different.
Where nothing observable turns on a rule, label it a preference so the reader knows it bends.
- **State a rule as a rule, with its exception in the same sentence.** Write absolutes imperatively ("Order parameters alphabetically, except in a pipeline module, where they follow the data"); keep *prefer* for a genuine trade-off.
A rule softened to *prefer* is ignored outright; a rule with a named exception is applied, and the exception with it.
- **Fit the rule's form to the failure it answers.** A missing fact gets the fact and its version; a misread rule, a wrong/right pair; a rule known but dropped under pressure — a harness reminder, a long task — its own line naming that pressure and saying the rule wins, since a rule silent about its rival loses to whichever spoke last.
- **Give a load-bearing rule its own line**, not the last sentence of a long paragraph, where it gets read past.
- **Show the anti-pattern for the most-broken rule** as one compact wrong/right pair — a fenced pair in a language-bound skill, a named pair in prose in a language-agnostic one, so it doesn't quietly become a Python skill.

## Name it

Name a skill **verb-first** in a few kebab-case words, so the name says when Claude reaches for it rather than what topic it covers: `write-tests`, not `testing-guide`.

- **`be-`** — a style to adopt (`be-functional`).
- **`build-`** — carry a plan out (`build-project`).
- **`design-`** — settle how something looks, reads or is shaped before it is built (`design-interface`, `design-pipeline`).
- **`plan-`** — settle a design before building (`plan-project`).
- **`review-`** — check against a standard and fix (`review-project`, `review-plugin`).
- **`setup-` / `structure-`** — arrange a project (`setup-python`, `structure-python`).
- **`use-`** — a tool or library (`use-git`, `use-polars`).
- **`write-`** — produce an artefact (`write-tests`).

Each skill is `skills/<name>/SKILL.md` plus any `references/` and `scripts/`; keep `skills/` flat, since the name already classifies it.

## Write the description

The description is the trigger: it and the plugin's start-up line, where it has one, are all Claude sees when deciding whether to load the skill.

**Draft it twice.** Write it before the body, so the skill is built toward a stated goal; rewrite it after, dropping what the body ended up not covering, adding what it grew to cover, checking that the body says when to deviate, and fixing any phrase that fires on the wrong task.
A description identical to its first draft means the second pass didn't happen.

**Keep it under 500 characters, and never past 1,000.**
Claude Code cuts each description at 1,536 characters, and once the session's descriptions together pass 1% of the context window it drops the least-used skills' descriptions, leaving only their names; every installed plugin shares that budget, so a long description costs some other skill its trigger (Claude Code docs, 2026-11).
`claude plugin details <plugin>@<marketplace>` prints each skill's always-on cost.

**Name the moment a skill fires, not its topic**: an act the session can see itself about to take — the first line of a kind of code, the first file of a new project, the first command that writes, the report that calls work finished — never a state the triggering work itself creates late.
In two unattended builds with every plugin loaded, skills whose triggers named an act loaded as the work reached them, while those named by topic ("for writing tests") were never invoked though tests were written, and one that waited for "a project that has a plan" never applied to a session that wrote its plan after the code.

**Name the same moment in the plugin's start-up line**, the copy always in view, since the listing can drop a description to its name.
A line that names a topic undoes a description that names a moment: a SQL skill described by "the first line of SQL" with the line "when writing SQL" fired in neither build.

Write plain prose with no backticks (see `write-markdown`), in this order:

1. **What it is** — a phrase naming the skill's subject and its main topics, not its rules; counterparts use parallel forms ("Functional programming done well — …" / "Object-oriented design done well — …").
2. **When to use it** — "Load it before <the moment> …", then any further contexts ("Use whenever …"), ending with the casual phrasings ("even if the user just says '…'").
   Cover the whole body and promise nothing it lacks.
3. **What it targets**, only where a version matters — "Targets Polars 2.x."
4. **Opt-in-ness**, for an opt-in style skill only, verbatim: "Opt-in: reach for <X> where it genuinely fits, not by default."
5. **A boundary**, only where a near neighbour would claim the same prompt — "Not for <…>, which is <skill>'s."

Other neighbours, references and house picks belong in the opening, which is read when the skill is followed; in the description they spend the shared budget on nothing that decides whether the skill loads.

## Open consistently

Every skill opens with these parts, in order:

1. **Placement** — a line or two saying what the skill is, the skills it **builds on** and the skills it **hands off to** ("for scaffolding, see `setup-python`"), as bare backticked names.
   A skill whose work runs on into another's, as a plan into its build, ends its steps with one that says to invoke the next by name before doing its work, since a hand-off named only in this line went unfollowed.
2. **Failure modes** — the two or three mistakes behind most of what goes wrong.
   Take them from what a real run got wrong; a mistake nobody makes spends attention the real ones needed.
3. **Language pointer**, only with a language reference — `**Language-agnostic here.** The Python specifics live in references/python.md.`
4. **Caveat**, one of two fixed shapes, omitted only for a skill that applies to nothing but the user's own material, or a review skill whose opening says what it does with another owner's work:
   - Applied to existing material: `**In an existing project, ask first.** Where a repo already has <X>, check with the user whether to keep it or apply <Y>, and prefer <Y> unless they choose to keep theirs.` — <Y> is this skill, or what it produces (`PLAN.md`).
   - Opt-in style: `**This is opt-in.** Reach for <X> where it genuinely fits (below), not by default.` — paired with a `## When to use` section and a closing fallback line.

## Structure the body

- **Use punchy section headings**: imperative for an action (`Pick a layout`), a noun for a catalogue (`Patterns`), sentence case.
- **Put the skill's main job first, then order by dependency**, so a reader never meets a term before its definition; synthesising sections (`Pick a layout`, `Run`) trail.
- **Fold one-line points into a catalogue section** rather than giving them a stub heading.
- **Keep cross-references live.** When you move or reword a rule, grep this skill and its neighbours for the section name and the rule's wording, so no pointer leads to nothing.

## Split off a reference

A language-agnostic skill states the principles, and `references/<language>.md` shows how they land; a skill varying by another axis, or tied to one library, splits by that axis or by topic.
Read `references/split-by-language.md` before writing the first such reference: it holds the fixed wording at both ends and the order inside.

- **The reference never restates a principle** — it shows the mechanics for one the skill states.
- **A reference earns its place by holding what the skill cannot**: mechanics too long for the body, a worked trap, a framework build-out.
An API listing does not — the reader already knows a filter takes a predicate, and the real traps get lost among the filler.
- **Keep only lines that would change what gets written.**
