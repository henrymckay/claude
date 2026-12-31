# Run the tests

How a case for `claude plugin eval` is chosen, graded and run so that its score means something; `SKILL.md`, Prove it, says which scores prove an edit.
Use the tool rather than a runner of your own, except for a personal skill in no plugin, tried in fresh sessions in a scratch folder.
`claude plugin eval init` drafts a suite, `skill-creator` compares two versions blind, and code.claude.com/docs/en/plugin-evals lists every field.
Facts here were checked against those docs on 2026-12-30.

## Write a case

- **Write it before the edit, from a real failure and never from the fix**, named for what it guards, in the user's everyday words and a made-up subject any reader knows, keeping the failure's shape and never the user's data, since a plugin may be public.
- **Let the prompt give away nothing the skill is there to say**: where the prompt states a rule, following it shows the rule neither to work nor to be needless.
- **Give it the conditions of the failure**: every plugin installed, or a scaffold with the work half done, since a one-line prompt passes where a long build missed the skill.
- **Ask whether a bad skill could pass it, whether a good one could fail it, and whether the user would care about what it measures**; rewrite one that fails any of the three.
- **Drop a case plain Claude passes easily**: run it once with the plugin and once without, then twice more where either failed.
  Keep one only as a guard, tagged so, where it shows that an edit does no harm, such as a cut that must lose no exception.
- **Give every skill a case that should load it and one that checks what it then does.**
  Only beside the near neighbour it is likeliest to be confused with, add one that should not load it (a `tool_used` grader on `Skill` with `min: 0` and `max: 0`), since every case is a paid session.

## Grade the result

- **A win is a better result than plain Claude's, never a step taken**: `regex` on a file's contents (`target: { source: file, path: <path> }`), or `llm` on the short closing message, with PASS and FAIL each stated as something to look for.
- **Graders on the method only show that a step ran** (`tool_used`, `tool_order`), so start their names with `method-` or `skill-fired`, report them apart, and count no win where only they separate the two sides.
- **Accept every right wording**: try each pattern on a right answer worded two ways and on a wrong one.
- **Know what the targets miss**: `files` holds the paths Claude created, not their contents, and `file_exists` passes over a file the scaffold wrote.

## Lock it before the edit

A case is locked once somebody other than its writer has checked it: by seeing it fail today for the reason the report gives or, for a new suite, by a `develop-plugin:fresh-reader`.
After that it changes only where it was wrong, never by the skill's editor, and the report lists each change.

**Keep some of a suite hidden** from whoever edits, about a quarter by default (2026-12), so that an edit fitted to the visible cases shows: in a folder outside the repository, whose path comes from the prompt or your own memory and is never written in the repository.
Whoever runs the hidden cases copies them into a scratch copy of the plugin, deletes it afterwards, checks that `git status --short` shows nothing new and returns only names and scores.
One an editor has read is replaced, and one that fails joins the visible set and is replaced.

## Match the user's settings

Both sides run on what the user has every day, or the scores flatter the skill:

- **Model and effort**: `--model` names their everyday model, effort not raised, for a trigger case too, since a skill that fires for a stronger model can stay silent for theirs.
- **Their `CLAUDE.md`**: a run leaves it out, which weakens plain Claude, so add its text with `append_system_prompt`, in a scratch copy and never in the repository.
- **Every plugin they use**: the tool refuses a case that names a plugin outside its target folder, so run one that needs several from a scratch folder holding copies of them all.
- **The judge**: `--judge-model sonnet`, a step above the default (2026-12), which marked a right answer wrong for its layout; a trigger case keeps the default.

## Run it

Say what a paid round will cost and cap it.

```bash
claude plugin eval . --case <name> --runs 3 --model <model> --judge-model sonnet --ablation with-without --scaffold --allow-tools Write Edit --max-cost-usd <usd> --no-publish --trust-plugin
```

- **Pass `--trust-plugin` and `--scaffold` only for a plugin whose source you have read**: the first stands in for the trust prompt, and the second runs the case's own script as the user, outside the sandbox.
- **Keep `--no-publish`**, or the report goes to claude.ai.
- **`--max-cost-usd` is checked before each run starts**: past it the tool stops with partial results and exit code 2.
- **Measure plain Claude once**, and again only when the case or the model changes; the runs between, and every trigger case, take `--ablation none`.
- **Raise a long case's limits in its `prompt.md`**: the defaults are 10 turns and 300 seconds.
- **List `Agent` under a trigger case's `disallowed_tools`** where its skill hands work to a subagent: leaving it out of `allowed_tools` does not withhold it, and the subagent runs the whole job after the case has already passed, at many times the cost.
- **Where the tool cannot run**, give fresh subagents the case with and without the skill's text.

## Read the scores

- **Take them from `aggregate-result.json`**, on the result graders alone, with the cost of a run beside each; flag a case with the same result at more than twice plain Claude's cost.
- **Give each version, old and new, three more runs where the result is closer than `SKILL.md`, Prove it, asks for.**
- **Read why plain Claude failed before counting a win**, since a command the sandbox blocks fails on both sides and flatters whichever got round it.
- **Rerun a case that scores 0 at no cost with an API or timeout note**: it never reached the model.
- **Return every score**, "not run" for a case that was not, each failing grader's words as printed, the commands and the result files, and never explain a failure away.
