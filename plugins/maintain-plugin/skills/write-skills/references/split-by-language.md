# Split a skill by language

The principle is in `SKILL.md`, Split off a reference; this is the fixed wording and order that make every split read alike.

## By language

- **The skill** closes with `## Language specifics`: "Read the file for the language you're working in:", a `- **Python** → references/python.md (…)` bullet, and "Add a new references/<language>.md when you work in another language rather than adding its specifics to this file."
- **The reference** opens with the H1 `<skill H1> in Python` and "The language-agnostic principles are in `SKILL.md`; this is how they land in Python[ with `<framework>`]."
- **Headings mirror** the skill wherever a topic appears in both; reference-only mechanics take their own names.
- **A build-out reference leads with its structure** (the package tree) and closes with `Run`; a style reference has neither and orders by dependency alone.

## By another axis

A skill whose specifics vary along another axis splits the same way under that axis's name — `write-sql` by engine, with `**Dialect-neutral here.**`, `references/duckdb.md` and a closing `## Dialect specifics`.

## By topic

A skill tied to one library has no language axis, so it splits by topic: `references/<topic>.md` cookbooks, each with its own H1 and scope line, and a closing `## Reference cookbooks` section.
