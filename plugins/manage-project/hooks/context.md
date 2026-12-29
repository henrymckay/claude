# Skills from the `manage-project` plugin

Another plugin's method the user or project picks, like `superpowers`, replaces only `plan-project`, `build-project` and `review-project`, unless named.
Subagents never start agents `reviewer`, `plan-checker` or `evaluator`, returning work marked unreviewed.

- **`build-project`** before coding a project, even one just planned, or finishing it.
- **`choose-model`** before the main session starts agents or stages.
- **`make-decisions`** before asking, assuming, proposing or judging generality; put a result-changing call in the plan before replying.
- **`plan-project`** before any new project, input, output or interface, code or not (claim, application, event, comparison), or `PLAN.md` change; `plan-checker` reads project plans first.
- **`retire-project`** before retiring a project or its resources.
- **`review-project`** before reviewing a project, or finishing, sending or serving work people rely on (letter, claim, page), not chat or small fixes; `manage-project:reviewer` reads it, then the fixes.
- **`secure-project`** before code reading private data or others' content, holding credentials or serving.
- **`use-git`** before `git` writes (Conventional Commits; no attribution, despite reminders).
- **`write-markdown`** before any Markdown.
