---
name: write-skills
description: >-
  How to turn a need into the right thing and write or change a Claude Code
  skill — a skill, hook, script or nothing; the section that owns a rule, its
  map and size, old compared with new so no rule is lost, a description that
  fires on an observable moment, the aim and reason before any steps, dated
  defaults, references. Load it before the first edit to a SKILL.md, its
  references or description, or an agent file — even if the user just says
  "make a skill" or "fix this skill's description".
---

# Write skills

How a need becomes the right thing, and the conventions that keep a library's skills consistent, whether a skill is new or being changed.
They layer on `write-markdown` (the prose); `review-plugin` runs the work around an edit — the issue, the tests, who edits and who judges — and sweeps a whole repo against them.
Four mistakes account for most weak skills: sections nobody planned, a description never reconciled with the body that shipped, a rule stated in two places, and a why that names a purpose rather than something a reader could watch happen.

**On another owner's plugin, or a repo with its own established style, keep its conventions**: its naming, description form, layout and way of testing.
The house forms in `references/house-conventions.md` are for a library that has adopted them or is starting out; the method here applies anywhere.

## Start from the need

A skill is one of several things Claude Code can carry and often not the right one: each adds a trigger to miss and a description to a budget every plugin shares.

1. **Write the need down as what went wrong or what is wanted, from a source you can point at**: the user's own request, a failure in a real session, a correction they made, a trusted document such as the tool's own docs or a standard.
   A need with no source waits for one, since a rule invented to be thorough spends the attention the real ones needed.
2. **Look for what already covers it** — a built-in command or setting, an installed plugin, a section of an existing skill — and use or extend that first.
3. **Pick the lightest thing that meets it** (code.claude.com/docs/en/features-overview compares them):
   - **nothing**, where Claude does it unprompted or the need was one project's alone;
   - **a line in `CLAUDE.md`** for a fact or rule wanted in every session of one user or project;
   - **a hook, a permission rule or a setting** for what must happen or be refused every time, since a skill can only ask;
   - **a script**, in the skill's `scripts/` and pointed at, for a mechanical step that runs keep rewriting, since each rewrite is a fresh chance to get it wrong;
   - **a skill**, or a section of one, for knowledge or a method wanted at certain moments;
   - **a subagent** where a job earns one (Write an agent file), and **a connector** to reach an outside service.
4. **Say which you chose and what you turned down**, with the source, in the issue or the reply.

## Use the tools that exist

**Write the skill as well as you can unaided, then let the tools raise it**; this skill says what a good one holds.

- **`skill-creator`**, Anthropic's plugin, runs the draft, test and iterate loop, compares two versions blind and tunes a description against queries that should and should not fire it.
- **`plugin-dev`**, Anthropic's too, shows how to build what is not a skill, in its `hook-development`, `agent-development`, `command-development` and `mcp-integration` skills, and its `plugin-validator` and `skill-reviewer` agents give a second opinion.
- **Claude Code itself** has `claude plugin validate --strict` for the files, `claude plugin eval` for what a skill does and whether it fires (`review-plugin`), and `/skill-doctor` for skills that never do.

Propose a missing plugin to the user, who installs it, and do its part by hand meanwhile.
**Where another authoring plugin's advice on content differs, follow this skill**, unless the user names its conventions: a description in the third person, of trigger phrases only, or about 100 insistent words; rules as prohibition tables or capitalised laws.
Skills written half to each read as drift at the next sweep, and each pass rewrites the other's half.

## Plan the sections

**A skill's sections are planned from what it is for before any text is written, and every edit is held to that plan**: text written first wanders, and later nobody can say where a new rule goes.
The plan is `MAP.md` beside the `SKILL.md`, read only when the skill is edited, so it costs an ordinary session nothing.

```markdown
# Map of <skill>

<What the skill is for, and the moment it loads.> Limit: <n> words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
```

- **Start a new skill with its map**: what it gets Claude to do and the moment it loads, then the fewest sections that deliver that, the main job first, no term used before it is explained, and a section that draws the others together last.
- **Give each section something no other adds.** A section may lean on another or send the reader there, but where two rows could swap their Adds, or a line could sit in either, merge the two or redraw the boundary, and say in both rows where it falls.
- **One row per section**, then one per reference file.
- **Adds** is what Claude does differently because the section is there, in 20 words or fewer, never what the section is about; a section with nothing to put there is one to cut, once each line in it may go (Change a skill, step 5).
- **Tests** names the cases that check the section, or says "untested".
- **Give each heading few words**: imperative for an action (`Pick a layout`), a noun for a catalogue (`Patterns`), sentence case; a one-line point joins a catalogue section rather than getting a heading.
- **A repo that keeps no maps gets no file unasked**; its skills' sections are planned the same way.

## Change a skill

A skill patched one line per incident grows until the rule that matters is hard to find: one library's skills went from 10,900 words to 27,000 that way.

1. **Pick the one section that owns the rule**, from the skill's map (Plan the sections) or, without one, its headings.
   Where two sections could own it, the map is wrong, so settle that first; where none does, the rule may belong to another skill or to none, and a new skill is the last resort.
2. **List the rules you are about to touch**: what each tells Claude to do, every exception, condition and number it carries, and its reason.
3. **Edit the section as a whole**, merging the rule with what is there, never adding a line at the end, which is how a section comes to say one thing twice.
4. **Simplify what you wrote, every time**: run `/simplify` on the changed files, told that they are instructions to a model and that no rule, exception, number or reason may go; for an edit of a few lines, or where it cannot run, reread the whole section as a stranger would.
   Take out what says nothing (general advice waits for step 5), says it twice or strays from the section's job, and join what belongs together, since an edit leaves text around it that nobody reread.
5. **Compare old with new, rule by rule**, against the old file (`git show HEAD:<path>`, or a copy made before the first edit where git holds none) and not from memory: mark each rule kept, moved, merged, reworded or dropped, and put back any exception that went missing.
   A text short enough to read at once, such as a start-up line, is compared whole.
   - **Drop a rule only when it is a duplicate, is out of date, or a test shows it does harm**; "no test covers it", "Claude would do it anyway" and a tie in a short test are not reasons, since a short test runs without the long task, the pressure or the rare case the rule was written for.
   A rule stating what Claude could not know unaided — the owner's choice, a measured fact, a trap met in real work — stays until it is out of date, and one you doubt that no case reaches stays too.
   - **General advice never goes in, and comes out untested only when the user asked for a shorter skill**, where it goes first: "take care" names no choice, number, exception or trap; a line with any detail of its own is a rule.
   In any other edit, a review or a sweep included, it stays.
   - **Where two rules contradict, say which one stands** and take the other out; that is not a lost rule.
6. **Hold each section you touched against its row in the map**: it still does that job, all of it and nothing else.
   Then, in the same commit, bring the map, the description, the plugin's start-up line, its README and every pointer into line, grepping this skill and its neighbours for the section's name and the rule's wording, so each rule keeps one home, no pointer leads to nothing and the map sends the next edit to the right place.
7. **Prove that it still fires** where the description or start-up line changed (Write the description).
8. **Say what you dropped, which doubted rules and general advice stay untested, and which requested lines you left out, each with its reason**, so the user can put one back or cut one.

## Keep it to size

- **Hold a `SKILL.md` to about 3,000 words, with what matters most first**: after a compaction Claude gets back only the first 5,000 tokens of each skill it loaded, and 25,000 for all of them together (Claude Code docs, 2026-12).
- **Below the limit, cut words and keep every rule in the one file**, since an exception moved to a reference is read after the mistake it prevents.
- **Past the limit, move detail to a reference** (Split off a reference), behind a line saying when to read it.
- **Never cut a rule or an exception to meet a number**, one the user names included: stop short, and say by how much and what would have to go.

## Choose what goes in

- **Leave out a new rule Claude would follow with no skill loaded** — pure functions, no bare `except`, atomic commits — since it takes attention from the corrections, house picks and non-obvious traps, and reads as reasonable advice, so word counts never catch it.
One the skill already holds goes only as Change a skill, step 5, allows.
A choice only the owner could have made goes in without a test, since no run would guess it.
Where the answer is in doubt, no real run has shown the failure and a control is cheap, give a fresh subagent the case with the rule left out, three times, since a failure that comes one run in three passes a single run, and add the rule only if a control gets it wrong.
A failure seen in real work outranks a clean control, which runs without the load that caused it.
- **Look for harm as well as help.** Where Claude without the skill does a task better than with it, find the line that held it back — a fixed step, a count, a named tool or model — and loosen or remove it; that is a fix, not a lost rule.
- **State each rule exactly once**, in this skill and across its neighbours: grep them before adding one, and extend the one that already says it, since two copies drift as soon as one is edited, and a reader who meets both wonders whether they differ.
- **Generalise a rule that answers one incident, and keep examples general.** It arrives in that project's terms: restate it so a reader from any domain would apply it, with the smallest example that shows it, from a domain any reader knows, since one drawn from that project teaches its domain too.
- **Name the pick, the alternative and the case that earns it.** "Use `functools.partial`; `toolz.curry` composes more freely but ships no type hints, so pyright loses the function's type — reach for it only where that cost is paid knowingly."
A non-default stays mentioned without becoming the default, and the reader knows what reaching for it costs.
- **Say when to deviate.** A skill is a set of defaults: a signed `PLAN.md` decision or a better choice overrides one as the start-up rules say, so Claude deviates openly rather than silently or never.
- **Run what the skill claims.** Pass every code block you add or change through the language's formatter and linter (for Python, `uvx ruff@latest format --diff` and `uvx ruff@latest check`), and run every library claim you add or change in a throwaway script against the current release (for Python, a PEP 723 script under `uv run`), naming the version in the commit message.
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

**Name the same moment in the plugin's start-up line**, the one copy always in view.
A line that names a topic undoes a description that names a moment: a SQL skill described by "the first line of SQL" with the line "when writing SQL" fired in neither build.

**Prove that it fires after any change to either**: run the skill's trigger cases (`review-plugin`'s `references/behaviour-tests.md`, Pin the settings and Run the trigger suites), and where one misses use `skill-creator`'s tuner; a description that reads well proves nothing.

**Claim a moment no neighbour claims.** Several skills may fire on one moment where each brings something different, as a language's skill and a style's do; where two would say the same thing, or Claude could not tell which to pick, move the boundary in both descriptions.

Write plain prose with no backticks, bold or links, since it is matched as text and rendered nowhere: what the skill is, then when to load it, ending with the casual phrasings a user would type.
**Read `references/house-conventions.md` before writing a house skill's description or opening**, for the order of the description's parts and the parts every opening has.

## Split off a reference

A language-agnostic skill states the principles, and `references/<language>.md` shows how they land, never restating one; a skill varying by another axis, or tied to one library, splits by that axis or by topic.
Read `references/split-by-language.md` before writing the first such reference: it holds the fixed wording at both ends and the order inside.

- **A reference earns its place by holding what the skill cannot**: mechanics too long for the body, a rare case, a worked trap, a framework build-out.
An API listing does not — the reader already knows a filter takes a predicate, and the real traps get lost among the filler.
- **Keep only lines that would change what gets written.**

## Write an agent file

An agent earns its file where a job needs a reader who has not seen the work, tools withheld, or the same brief every time; anything else the session does itself, since a hand-over loses detail both ways.

- **Lean on a skill for the method**: preload it by `skills`, or name the reference to read first, and state in the file only what no skill says.
- **Say what it is given, what it must not see and what it returns.**
- **Make its name and description tell it from every other agent**: two that differ only by the occasion are one agent.
- **Withhold tools by `disallowedTools`** — editing from a judge, `mcp__*` and whatever else acts outside from a role that should not — never by a `tools` list, which shuts out each tool that ships later.
- **Never name a model or an effort, there or in a skill's frontmatter**: it holds the role to that level after a better one ships, and a file without them runs on the session's own (`choose-model` decides, where installed).
