# Rules in the eleven skills, before the rebuild

One file per skill, listed by the rule keeper at the `before-rebuild` tag, so every rule can be accounted for after an edit.
Temporary: deleted with `rebuild.md` when the rebuild closes.

Each `<skill>.csv` holds one row per rule:

- **id** — the skill's initials and a number, stable for the whole rebuild.
- **section** — the heading it sits under, or the reference file's name and heading.
- **rule** — what Claude is told to do, in 35 words or fewer, complete enough to judge a reworded copy against.
- **exceptions** — every condition, exception, limit or number the rule carries; empty when there is none.
- **why** — the reason or evidence the skill gives; `not stated` when it gives none.
- **kind** — `rule`, `default`, `fact` (a price, a version, a tool's behaviour) or `pointer` (sends the reader elsewhere).
- **also in** — the id, or skill and section, of each other place that states the same rule; empty when it stands alone.
