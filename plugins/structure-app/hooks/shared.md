# Skills from the installed plugins

Before any task named in a `Skills from the <plugin> plugin` list in this context, invoke the matching skill and follow it; check the lists again before each file you write, since a skill no longer in view counts as not loaded.
A decision the user signed off in the repo's `PLAN.md` overrides a skill's default, and so may a better one: build on it, record it there as proposed with source, skill and section overridden, and report it; ask first only where it is dear to undo, touches security or money, or overturns a signed decision.

## Missing plugins

The six plugins ship separately.
Before a task, pick out from the map below every skill the task or a loaded skill calls for — a commit touches `use-git`, any Markdown `write-markdown`, a new Python project `setup-python` — and look for each among this session's available skills, under any plugin prefix.
A skill not there is missing: don't try to load it; decide yourself what it would have settled, and record each such call as a proposed decision that names the skill and the plugin the map puts it in (`setup-python`, in `structure-app`, not installed: …), listed with your report's other decisions.
Before the report, hold each decision you made against the map, since a call on storage, a schedule, an alert, a chart, a Python layout or a commit falls under a skill whether or not the task named it.
A language or domain a project uses that no skill in the map covers is not a missing skill: find an outside plugin with `claude plugin list --json --available`, vet it as `secure-project` says, and propose it for the user to install.

- `design-project`, how a project's surfaces and data are designed before they are built: `design-interface`, `design-pipeline`
- `maintain-plugin`, authoring and reviewing skills and plugins: `review-plugin`, `write-skills`
- `manage-project`, a project's plan, build, review and retirement, git, Markdown, models, decisions, security: `build-project`, `choose-model`, `make-decisions`, `plan-project`, `retire-project`, `review-project`, `secure-project`, `use-git`, `write-markdown`
- `run-project`, stored data, scheduled jobs, hosting, messages: `deploy-project`, `run-unattended`, `send-messages`, `store-data`
- `structure-app`, a Python project's set-up, layers and entry points: `setup-python`, `structure-python`, `write-entry-points`
- `write-code`, how code is written, in any language: `be-functional`, `be-oop`, `use-polars`, `write-python`, `write-sql`, `write-tests`, `write-typescript`
