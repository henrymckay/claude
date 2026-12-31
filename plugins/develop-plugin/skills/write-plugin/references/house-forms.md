# House forms

The fixed forms of the user's own library, so its skills read alike.

## Name a skill, plugin or repository

A few kebab-case words, verb first, so the name says when Claude reaches for it: `write-tests`, not `testing-guide`.
Each skill is `skills/<name>/SKILL.md` with its `MAP.md` and any `references/`, `scripts/` and `assets/`; `skills/` stays flat, since the name already classifies it.
A plugin is named verb first too.

Use one of these prefixes where it fits, else the plain verb for the job (`secure-project`):

- **`be-`** — a style to adopt.
- **`build-`** — carry a plan out.
- **`design-`** — settle how something looks, reads or is shaped before it is built.
- **`plan-`** — settle a design before building.
- **`review-`** — check against a standard and fix.
- **`setup-`, `structure-`** — arrange a project.
- **`use-`** — a tool or library.
- **`write-`** — produce an artefact.

A repository with one plugin takes its name, with a prefix such as `claude-` in front where wanted; one with several is named for the area they cover.

## Lay out the text

Beyond what `SKILL.md`, Word each rule, says of any skill:

- **Headings** in sentence case and few words: imperative for an action (`Pick a layout`), a noun for a catalogue (`Patterns`), which a one-line point joins rather than getting a heading.
- **Sentences** as instructions, each on its own line, so a reworded one is a one-line diff, and in British spelling.

## Phrase a description

In the order `SKILL.md`, Make it load, gives:

1. **What it is**: the subject and its main topics, not its rules; counterparts take parallel forms ("Functional programming done well — …", "Object-oriented design done well — …").
2. **When to load it**: "Load it before <the moment>", any further contexts, then the casual phrasings.
3. **The version it targets**, only where one matters.
4. **For an opt-in style**: "Opt-in: reach for <X> where it genuinely fits, not by default."
5. **A boundary**, only where a near neighbour would claim the same prompt: "Not for <…>, which is <skill>'s."

Other neighbours and references belong in the opening: here they spend the shared budget without helping the skill load.

## Open a skill

1. **Placement** — a line or two on what the skill is, what it builds on and what it hands off to, as bare backticked names.
2. **The few mistakes behind most of what goes wrong**, taken from what a real run got wrong.
3. **A language pointer**, only with a language reference: `**Language-agnostic here.** The Python specifics live in references/python.md.`
4. **When it bends**, in the skill's own words, here or in its first section; left out only where the skill applies to nothing but the user's own material, or is a review skill whose opening says what it does with another owner's work:
   - **In an existing project**, its own style is kept when adding to it, and the skill applies when starting, rewriting or restyling one, or when the user asks; a safety rule holds either way.
   - **An opt-in style** is for where it genuinely fits, not the default, with a `## When to use` section and a closing fallback line.

## Split a skill

The skill states the principles and each reference shows how they land.

- **By language** — the skill closes with `## Language specifics`: "Read the file for the language you're working in:", a bullet per file (`- **Python** → references/python.md (…)`), and "Add a new references/<language>.md when you work in another language rather than adding its specifics to this file."
  The reference is titled `<skill title> in Python` and opens "The language-agnostic principles are in `SKILL.md`; this is how they land in Python."
  Its headings mirror the skill's wherever a topic is in both.
  One that shows a whole build leads with its package tree and closes with `Run`; one on style has neither, and orders its topics by dependency alone.
- **By another axis**, such as a SQL engine — the same, under that axis's name: `**Dialect-neutral here.**`, `references/<engine>.md`, `## Dialect specifics`.
- **By topic**, for a skill tied to one library — `references/<topic>.md`, each with its own title and scope line, under a closing `## Reference cookbooks`.
