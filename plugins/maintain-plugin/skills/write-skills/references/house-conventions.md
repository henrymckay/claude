# House conventions

The fixed forms a skill takes in a library that has adopted these conventions: its name's prefix, the order of its description and the parts of its opening.
`SKILL.md` says why each matters; on another owner's plugin, keep that plugin's forms instead.

## Name it

A skill's name is verb-first (`SKILL.md`, Name it), with one of these prefixes where it fits, else the plain verb for the job (`secure-project`, `send-messages`):

- **`be-`** — a style to adopt (`be-functional`).
- **`build-`** — carry a plan out (`build-project`).
- **`design-`** — settle how something looks, reads or is shaped before it is built (`design-interface`, `design-pipeline`).
- **`plan-`** — settle a design before building (`plan-project`).
- **`review-`** — check against a standard and fix (`review-project`, `review-plugin`).
- **`setup-` / `structure-`** — arrange a project (`setup-python`, `structure-python`).
- **`use-`** — a tool or library (`use-git`, `use-polars`).
- **`write-`** — produce an artefact (`write-tests`).

## Order the description

Write the description in this order:

1. **What it is** — a phrase naming the skill's subject and its main topics, not its rules; counterparts use parallel forms ("Functional programming done well — …" / "Object-oriented design done well — …").
2. **When to use it** — "Load it before <the moment> …", then any further contexts ("Use whenever …"), ending with the casual phrasings ("even if the user just says '…'").
3. **What it targets**, only where a version matters — "Targets Polars 2.x."
4. **Opt-in-ness**, for an opt-in style skill only, verbatim: "Opt-in: reach for <X> where it genuinely fits, not by default."
5. **A boundary**, only where a near neighbour would claim the same prompt — "Not for <…>, which is <skill>'s."

Other neighbours, references and house picks belong in the opening, which is read when the skill is followed; in the description they spend the shared budget on nothing that decides whether the skill loads.

## Open consistently

Every skill opens with these parts, in order:

1. **Placement** — a line or two saying what the skill is, the skills it **builds on** and the skills it **hands off to** ("for scaffolding, see `setup-python`"), as bare backticked names.
   A skill whose work runs on into another's, as a plan into its build, ends its steps with one that says to invoke the next by name before doing its work, since a hand-off named only in this line went unfollowed.
2. **Failure modes** — the few mistakes behind most of what goes wrong.
   Take them from what a real run got wrong; a mistake nobody makes spends attention the real ones needed.
3. **Language pointer**, only with a language reference — `**Language-agnostic here.** The Python specifics live in references/python.md.`
4. **Caveat**, one of two fixed shapes, omitted only for a skill that applies to nothing but the user's own material, or a review skill whose opening says what it does with another owner's work:
   - Applied to existing material: `**In an existing project, keep its <X>** when adding to it, and apply this skill when starting, rewriting or restyling one, or when the user asks.` — a project's own style wins when adding to it and the house style when starting afresh, and a safety rule holds either way.
   - Opt-in style: `**This is opt-in.** Reach for <X> where it genuinely fits (below), not by default.` — paired with a `## When to use` section and a closing fallback line.
