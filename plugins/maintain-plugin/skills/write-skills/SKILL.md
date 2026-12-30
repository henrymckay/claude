---
name: write-skills
description: >-
  How to turn a need into the right thing and write or change a Claude Code
  skill — a skill, hook, script or nothing; the section that owns a rule, its
  map and size, old compared with new so no rule is lost, a description that
  fires on an observable moment, the aim and reason before any steps, dated
  defaults, references. Load it before the first edit to a SKILL.md, its
  references, a description or an agent file — even if the user just says
  "make a skill" or "fix this description".
---

# Write skills

How a need becomes the right thing, and the conventions that keep a library's skills consistent, whether a skill is new or being changed.
They layer on `write-markdown` (the prose); `review-plugin` runs the work around an edit — the issue, the tests, who edits and who judges — and sweeps a whole repo against them.
Anthropic's `skill-creator` plugin, if installed, runs the draft, test and iterate loop and tunes a description against queries that should and should not trigger it; without it, run the control in Leave out what Claude does unprompted by hand and check triggering with the plugin's trigger suite (`review-plugin`).
Three mistakes account for most weak skills: a description never reconciled with the body that shipped, a rule stated in two places that then drift apart, and a why that names the rule's purpose rather than something a reader could watch happen.

**On another owner's plugin, or a repo with its own established style, keep its conventions**: its naming, description form, layout and way of testing.
The house forms in `references/house-conventions.md` are for a library that has adopted them or is starting out; the method here applies anywhere: start from the need, one home per rule, old compared with new, a why a reader can watch.

**Beside another authoring plugin, this skill sets what a skill says and theirs set how it is made.** With `skill-creator`, `plugin-dev` or `superpowers` loaded too, use their loops, scaffolds and validators; where their advice on content differs — a description in the third person, of trigger phrases only, or about 100 insistent words; rules as prohibition tables or capitalised laws — follow this skill, unless the user names the other plugin's conventions.
Skills written half to one set and half to the other read as drift at the next sweep, and each pass rewrites the other's half.

## Start from the need

A skill is one of several things Claude Code can carry and often not the right one: each adds a trigger to miss and a description to a budget every plugin shares.

1. **Write the need down as what went wrong or what is wanted, from a source you can point at**: the user's own request, a failure in a real session, a correction they made, a trusted document such as the tool's own docs or a standard.
   A need with no source waits for one, since a rule invented to be thorough spends the attention the real ones needed.
2. **Look for what already covers it** — a built-in command or setting, an installed plugin, a section of an existing skill — and use or extend that first.
3. **Pick the lightest thing that meets it** (code.claude.com/docs/en/features-overview compares them):
   - **nothing**, where Claude does it unprompted or the need was one project's alone;
   - **a line in `CLAUDE.md`** for a fact or rule wanted in every session of one user or project;
   - **a hook, a permission rule or a setting** for what must happen or be refused every time, since a skill can only ask;
   - **a script** for a mechanical step that runs keep rewriting;
   - **a skill**, or a section of one, for knowledge or a method wanted at certain moments;
   - **a subagent** for a role that needs a fresh context or its own tools, and **a connector** to reach an outside service.
4. **Say which you chose and what you turned down**, with the source, in the issue or the reply.

## Change a skill

A skill patched one line per incident grows until the rule that matters is hard to find: one library's skills went from 10,900 words to 27,000 that way.

1. **Pick the one section that owns the rule**, from the skill's map (Keep a map) or, without one, its headings.
   Where two sections could own it, the map is wrong, so settle that first; where none does, the rule may belong to another skill or to none, and a new skill is the last resort, since it is one more trigger to miss.
2. **List the rules you are about to touch**: what each tells Claude to do, every exception, condition and number it carries, and its reason.
3. **Edit the section as a whole**, merging the rule with what is there, never adding a line at the end, which is how a section comes to say one thing twice.
4. **Compare old with new, rule by rule**, against the old file (`git show HEAD:<path>`) and not from memory: mark each rule kept, moved, merged, reworded or dropped, and put back any exception that went missing.
   A text short enough to read at once, such as a start-up line, is compared whole.
   Where `review-plugin` runs the edit, its rule keeper does this instead of the editor.
   - **Drop a rule only when it is a duplicate, is out of date, or a test shows it does harm**; "no test covers it", "Claude would do it anyway" and a tie in a short test are not reasons, since a short test runs without the long task, the pressure or the rare case the rule was written for.
   A rule stating what Claude could not know unaided — the owner's choice, a measured fact, a trap met in real work — stays until it is out of date, and one you doubt that no case reaches stays too, named as untested in step 6.
   - **General advice never goes in, and comes out untested only when the user asked for a shorter skill**, where it goes first: "take care" names no choice, number, exception or trap; a line with any detail of its own is a rule.
   In any other edit, a review or a sweep included, it stays, listed with the untested rules.
   - **Where two rules contradict, say which one stands** and take the other out; that is not a lost rule.
5. **Bring the map, the description, the plugin's start-up line, its README and every pointer into line** (Keep cross-references live), so each rule keeps one home and nothing describes the skill as it was.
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

- **Hold a `SKILL.md` to about 3,000 words, with what matters most first**: after a compaction Claude gets back only the first 5,000 tokens of each skill it loaded, and 25,000 for all of them together (Claude Code docs, 2026-12).
- **Below the limit, cut words and keep every rule in the one file**, since an exception moved to a reference is read after the mistake it prevents.
- **Past the limit, move detail to a reference** — long mechanics, a rare case, a worked trap — behind a line saying when to read it.
- **Put a role's brief, tools and preloaded skills in the plugin's `agents/<role>.md`**, which Claude Code applies, where a skill can only ask.
Withhold tools by `disallowedTools` — editing from a judge, `mcp__*` and whatever else acts outside from a role that should not — never by a `tools` list, which shuts out each tool that ships later.
**Never a model or an effort, there or in a skill's frontmatter**: it holds the role to that level after a better one ships, and a file without them runs on the session's own (`choose-model` decides, where installed).
- **Never cut a rule or an exception to meet a number**, one the user names included: stop short, and say by how much and what would have to go.

## Choose what goes in

- **Leave out what Claude does unprompted.** Before a rule goes in, ask whether Claude would follow it with no skill loaded — pure functions, no bare `except`, atomic commits — and leave it out if so; it spends the attention that the corrections, house picks and non-obvious traps needed, and it reads as reasonable advice, so word counts never catch it.
It never takes a rule out: one the skill already holds goes only as Change a skill, step 4, allows.
A choice only the owner could have made goes in without a test, since no run would guess it.
Where the answer is in doubt, no real run has shown the failure and a control is cheap, settle it with one: give a fresh subagent the case with the rule left out, three times, since a failure that comes one run in three passes a single run, and add the rule only if a control gets it wrong.
A failure seen in real work outranks a clean control, which runs without the load that caused it.
- **Look for harm as well as help.** Where Claude without the skill does a task better than with it, find the line that held it back — a fixed step, a count, a named tool or model — and loosen or remove it; that is a fix, not a lost rule.
- **State each rule exactly once**, in this skill and across its neighbours: grep them before adding one, and if one already says it, extend that.
A rule stated twice drifts as soon as one copy is edited, and a reader who meets both wonders whether they differ.
- **Generalise a rule that answers one incident.** It arrives in that project's terms; restate it so a reader from any domain would apply it.
- **Keep examples general.** An example drawn from the project that prompted a rule teaches its domain along with the rule; use the smallest example that shows the rule, from a domain any reader knows.
- **Name the pick, the alternative and the case that earns it.** "Use `functools.partial`; `toolz.curry` composes more freely but ships no type hints, so pyright loses the function's type — reach for it only where that cost is paid knowingly."
A non-default stays mentioned without becoming the default, and the reader knows what reaching for it costs.
- **Say when to deviate.** A skill is a set of defaults: a `PLAN.md` decision the user signed off overrides one, and so does a better choice Claude finds, built on and recorded as proposed, so it deviates openly rather than silently or never; the start-up rules say when it asks first.
- **Ship a script when runs keep writing the same one.** Put it in the skill's `scripts/` and point at it, since each rewrite is a fresh chance to get it wrong.
- **Run what the skill claims.** Pass every code block through the language's formatter and linter (for Python, `uvx ruff@latest format --diff` and `uvx ruff@latest check`), and run every library claim in a throwaway script against the current release (for Python, a PEP 723 script under `uv run`), naming the version in the commit message.
Reading passes examples the linter fails and claims the library contradicts.

## Word each rule

- **Make the why an observable consequence.** "Define `__all__` to make the API explicit" gives a purpose nobody can check; "mark a re-export with a redundant alias, or the linter reads it as an unused import" says what happens, and a reader can watch it happen.
A purpose-only why gets applied by feel and drifts; write the rule so that following and breaking it look different.
Where nothing observable turns on a rule, label it a preference so the reader knows it bends.
- **Say what the work is for and what good looks like before how to do it**, and fix a step, an order or a count only where a real failure showed it matters, naming the failure.
Claude given the aim and the reason finds a better route as models and tools improve; a skill that scripts the route holds it to the day it was written.
- **Write a model, effort, tool, version or count as a dated default with its reason, never a ceiling**, in wording that needs no edit when the next one ships: "the strongest model available", not its name.
Safety, money, a limit the user set and a fact stay absolute.
- **State what is a rule as a rule, with its exception in the same sentence** ("Order parameters alphabetically, except in a pipeline module, where they follow the data"); keep *prefer* for a genuine trade-off.
A rule softened to *prefer* is ignored outright; a rule with a named exception is applied, and the exception with it.
- **Fit the rule's form to the failure it answers.** A missing fact gets the fact and its version; a misread rule, a wrong/right pair; a rule known but dropped under pressure — a harness reminder, a long task — its own line naming that pressure and saying the rule wins, since a rule silent about its rival loses to whichever spoke last.
- **Give a load-bearing rule its own line**, not the last sentence of a long paragraph, where it gets read past.
- **Show the anti-pattern for the most-broken rule** as one compact wrong/right pair — a fenced pair in a language-bound skill, a named pair in prose in a language-agnostic one, so it doesn't quietly become a Python skill.

## Name it

Name a skill **verb-first** in a few kebab-case words, so the name says when Claude reaches for it rather than what topic it covers: `write-tests`, not `testing-guide`; `references/house-conventions.md` lists the house prefixes.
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

Write plain prose with no backticks (see `write-markdown`): what the skill is, then when to load it, ending with the casual phrasings a user would type; cover the whole body and promise nothing it lacks.
**Read `references/house-conventions.md` before writing a house skill's description or opening**, for the order of the description's parts and the parts every opening has.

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
