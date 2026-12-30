# Write and run the tests

How a case for `claude plugin eval` is chosen, graded and run, whether it checks what a skill makes Claude do or only that the skill fires.
Use the tool as it is, never a runner of your own, except for a personal skill that is in no plugin, tried in fresh sessions in a scratch repository: `claude plugin eval init` drafts a suite, `claude plugin eval init --bare <name>` a blank case, and code.claude.com/docs/en/plugin-evals lists every field.
Choosing checks in general — the failures that matter most, the cheapest check that catches each, each shown to fail on a bad version, the set and its cost shown before a costly run — is `plan-project`'s `references/write-the-plan.md`, Choose the checks; this file holds what is particular to testing a skill.

## Choose the case

- **Start from a real failure**: an open issue, a past sweep's finding, or a shape seen in a real session.
- **Carry the shape, never the data**: set the case in a made-up subject any reader knows, since a plugin's repository may be public.
- **Give it the load the failure had**, such as every plugin installed, or a scaffold with the work half done: a one-line prompt passes where a long build missed the skill.
- **Ask whether a bad skill could pass it, and whether the user would care about what it measures**; a case that fails either question is rewritten.
- **Drop a case plain Claude passes easily**: run it once on each side, then twice more where either failed.
Keep one only as a guard, tagged so, where it shows that an edit does no harm, such as a cut that must lose no exception.
- **Give every skill at least one case that checks behaviour**, beside the one that should fire it.

## Retest for a new model

When the user's everyday model changes, run each behaviour case three times without the plugin before the next sweep.
Where all three pass, propose the rule behind the case for removal, unless it is the user's own choice, a fact Claude could not know, or there for safety or money; a rule no case reaches stays, named as unchecked.

## Write the graders

- **Result graders decide a win**: they read what was written, decided or said.
Use `regex` on a file's contents (`target: { source: file, path: <path> }`), and `llm` on the short closing message, with PASS and FAIL each stated as something to look for.
- **Method graders only show that a step ran**: an agent was called, a model was used, a skill loaded (`tool_used`, `tool_order`).
Start their names with `method-` or `skill-fired`, and report them apart as "method ran"; a case where only they separate the two sides is not a win.
- **Accept every right wording.** Try each pattern against a right answer worded two ways and against a wrong one before the case is locked.
- **Know what the targets miss**: `files` lists the paths Claude created, not their contents, and `file_exists` passes over a file the scaffold wrote.

## Lock it

A new case is locked, before the skill is edited, once somebody other than its writer has checked it: the coordinating session for one issue's case, by seeing it fail today for the reason the issue gives, and a `skill-reviewer` for a new suite.
Only a tester changes a locked case, only when it is wrong rather than failed, and the report lists each change.

## Pin the settings

Both sides run on the settings the user has every day, or the scores flatter the skills:

- **Model and effort**: `--model` names their everyday model, with the effort not raised.
A trigger case runs on that model too, since a skill that fires for a stronger one can stay silent there.
- **Their `CLAUDE.md`**: a run leaves it out, which makes plain Claude weaker than the one they use, so add its text to each case with `append_system_prompt`, in the scratch copy below.
- **Every plugin they use**: the tool refuses a case that names a plugin outside its target folder, so tag a case that needs several, and run it from a scratch folder that holds copies of them all, with its `plugins` paths pointing inside.
- **The judge**: one step above the tool's small default (today `--judge-model sonnet`), since the default marked a right answer wrong for how it was laid out.
Only a trigger grader or a hook stays on the small default, and a gap probe, where a fresh agent tries a case without the rule, runs on the user's everyday model, as any test of plain Claude does.

## Run it

```bash
claude plugin eval . --case <name> --runs 3 --model <model> --judge-model sonnet --ablation with-without --scaffold --allow-tools Write Edit --no-publish --trust-plugin
```

- **Run three times before the edit and three times after**, and hand back every score; `review-plugin`'s Test in rounds says what they prove.
- **Measure plain Claude once**, and again only when the test or the model changes; the runs in between take `--ablation none`.
- **Cap a paid round with `--max-cost-usd`**, set from the round's budget: the tool checks it before each run starts and stops with partial results and exit code 2 once it is reached.
- **Read the scores in `aggregate-result.json`**, comparing the sides on the result graders alone, and put the cost of a run beside each score.
- **Read why plain Claude failed before counting a win**, since a command the sandbox blocks fails on both sides and flatters whichever got round it.
- **Pass `--trust-plugin` only for a plugin whose source you have read**: it stands in for the trust prompt no unattended run can answer.
- **Rerun a case that scores 0 at no cost with an API or timeout note**, which never reached the model, rather than reword its description.

## Run the trigger suites

Every plugin folder a change touched runs its whole suite, and each case passes:

```bash
claude plugin eval . --model <everyday model> --ablation none --no-publish --trust-plugin
```

- **Add `--scaffold` where a case names a `scaffold_script`**, which otherwise runs in an empty folder, and `--allow-tools Write` where a case writes a file.
- **Each skill has a case that should fire it**, in the words the user would type.
A skill with a near neighbour that could claim its prompts also gets one that should not, a `tool_used` grader on `Skill` with `min: 0` and `max: 0`, added only where the two are likeliest to be confused, since every case is a paid session.
- **A case whose skill hands its work to a subagent lists `Agent` under `disallowed_tools`** in its `prompt.md`, since `allowed_tools` does not withhold it and the subagent runs the whole stage after the `Skill` call has already passed, at many times the cost and up to the cap.
One whose skill works at length inline raises `timeout_seconds` above the 300-second default instead.
- **Leave out plain Claude's side with `--ablation none`** for a trigger case: it cannot fire a skill that is not installed.
