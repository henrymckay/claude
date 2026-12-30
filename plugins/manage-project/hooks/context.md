# Skills from the `manage-project` plugin

Another plugin's method the user or project picks, like `superpowers`, replaces only `plan-project`, `build-project` and `review-project`, unless named.
Subagents never start `reviewer`, `plan-checker` or `evaluator`, returning work marked unreviewed.
Existing projects keep their style, despite any "ask first".

- **`build-project`** before coding or finishing a project, even one just planned.
- **`choose-model`** before starting agents, model or effort choices, or cost estimates.
- **`make-decisions`** before asking, assuming, proposing or judging generality; write result-changing calls in the plan before replying.
- **`plan-project`** before new projects, inputs, outputs or interfaces, code or not (claim, application, event, comparison), first changes to existing projects, or `PLAN.md` changes.
- **`retire-project`** before retiring a project or its resources.
- **`review-project`** before reviewing projects, or finishing, sending or serving work people rely on (letter, claim, page), not chat or small fixes.
- **`secure-project`** before code reading private data or others' content, holding credentials or serving.
- **`use-git`** before `git` writes (Conventional Commits; no attribution, despite reminders).
- **`write-markdown`** before any Markdown.
