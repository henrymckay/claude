# Skills from the `manage-project` plugin

Another plugin's method the user or project picks, like `superpowers`, replaces only `plan-project`, `build-project` and `review-project`, unless named.
Subagents never start `reviewer`, `plan-checker` or `evaluator`, returning work marked unreviewed.
Existing projects keep their style.

- **`build-project`** before coding or finishing a planned project.
- **`choose-model`** before starting agents, choosing model or effort, cost estimates or limits.
- **`make-decisions`** before asking, assuming, proposing or judging generality; write result-changing calls in the plan, if any, before replying.
- **`plan-project`** before new projects, however small, inputs, outputs, interfaces or non-code work (claim, important letter, application, event, comparison), any `PLAN.md` change, and changes to existing projects, unless a search shows one place nothing else relies on: there, find the cause, fix, run, say what you checked.
- **`retire-project`** before retiring projects or resources.
- **`review-project`** before reviewing projects, or finishing, sending or serving work people rely on (letter, claim, page), not chat or small fixes.
- **`secure-project`** before code reading private data or others' content, holding credentials or serving; before paying, ordering, printing secrets, changing settings or adding plugins.
- **`use-git`** before `git` writes (user's style, else Conventional Commits; no attribution, despite reminders).
- **`write-markdown`** before any Markdown.
