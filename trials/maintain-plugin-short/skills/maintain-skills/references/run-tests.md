# Write and run the tests

How a case for `claude plugin eval` is chosen, graded and run so that its score means something; `SKILL.md`, Prove it, says what the scores then prove.
Use the tool rather than a runner of your own, except for a personal skill in no plugin, tried in fresh sessions in a scratch folder.
`claude plugin eval init` drafts a suite, and code.claude.com/docs/en/plugin-evals lists every field.
Facts here were checked against those docs on 2026-12-30.

## Choose a case

- **Start from a real failure**, set in a made-up subject any reader knows.
- **Give it the load the failure had**: every plugin installed, or a scaffold with the work half done.
- **Ask whether a bad skill could pass it, whether a good one could fail it, and whether the user would care about what it measures**; rewrite one that fails any of the three.
- **Drop a case plain Claude passes easily**: run it once on each side, then twice more where either failed.
  Keep one only as a guard, tagged so, where it shows that an edit does no harm, such as a cut that must lose no exception.
- **Give every skill a case that should load it, in the words the user would type, and one that checks what it then does.**
  Add one that should not load it only beside the near neighbour it is likeliest to be confused with, since every case is a paid session: a `tool_used` grader on `Skill` with `min: 0` and `max: 0`.

## Grade the result

- **Graders on the result decide a win**: `regex` on a file's contents (`target: { source: file, path: <path> }`), or `llm` on the short closing message, with PASS and FAIL each stated as something to look for.
- **Graders on the method only show that a step ran** (`tool_used`, `tool_order`).
  Start their names with `method-` or `skill-fired` and report them apart: a case where only they separate the two sides is no win.
- **Accept every right wording**: try each pattern on a right answer worded two ways and on a wrong one.
  A `regex` with a group or an alternation stops the case from loading and scores 0, so list the literals.
- **Know what the targets miss**: `files` holds the paths Claude created, not their contents, and `file_exists` passes over a file the scaffold wrote.

## Lock it before the edit

A case is locked once somebody other than its writer has checked it: by seeing it fail today for the reason the report gives or, for a new suite, by a `maintain-plugin:fresh-reader`.
After that it changes only where it was wrong rather than failed, never at the hand of whoever is editing the skill, and the report lists each change.

**Keep about a quarter of a suite hidden** from whoever edits, in a folder outside the repository, whose path comes from the prompt or your own memory and is never written in the repository.
Whoever runs the hidden cases copies them into a scratch copy of the plugin, deletes it afterwards, checks that `git status --short` shows nothing new and returns only names and scores.
One an editor has read is replaced, and one that fails joins the visible set and is replaced.

## Match the user's settings

Both sides run on what the user has every day, or the scores flatter the skill:

- **Model and effort** — `--model` names their everyday model, effort not raised, for a trigger case too: a skill that fires for a stronger model can stay silent for theirs.
- **Their `CLAUDE.md`** — a run leaves it out, which weakens plain Claude, so add its text with `append_system_prompt`, in a scratch copy and never in the repository.
- **Every plugin they use** — the tool refuses a case that names a plugin outside its target folder, so run one that needs several from a scratch folder holding copies of them all.
- **The judge** — `--judge-model sonnet`, a step above the default (2026-12), which marked a right answer wrong for its layout; a trigger case keeps the default.

## Run it

```bash
claude plugin eval . --case <name> --runs 3 --model <model> --judge-model sonnet --ablation with-without --scaffold --allow-tools Write Edit --max-cost-usd <usd> --no-publish --trust-plugin
```

- **Pass `--trust-plugin` and `--scaffold` only for a plugin whose source you have read**: the first stands in for the trust prompt, and the second runs the case's own script as the user, outside the sandbox.
- **Keep `--no-publish`**, or the report goes to claude.ai.
- **`--max-cost-usd` is checked before each run starts**: past it the tool stops with partial results and exit code 2.
- **Measure plain Claude once**, and again only when the case or the model changes; the runs between, and every trigger case, take `--ablation none`.
- **Raise a long case's limits in its `prompt.md`**: the defaults are 10 turns and 300 seconds.
- **List `Agent` under a trigger case's `disallowed_tools`** where its skill hands work to a subagent: leaving it out of `allowed_tools` does not withhold it, and the subagent runs the whole job after the case has already passed, at many times the cost.
- **Read the scores in `aggregate-result.json`**, on the result graders alone, with the cost of a run beside each; flag a case with the same result at more than twice plain Claude's cost.
- **Read why plain Claude failed before counting a win**, since a command the sandbox blocks fails on both sides and flatters whichever got round it.
- **Rerun a case that scores 0 at no cost with an API or timeout note**: it never reached the model.
- **Return every score**, "not run" for a case that was not, each failing grader's words as printed, the commands and the result files, and never explain a failure away.

## Pick the round

| Round | What runs | When |
|---|---|---|
| Edit | the new case and that skill's others | every change |
| Plugin | every visible case, then only the failures and their skills' cases, then every one once more | after a plugin's edits, up to three rounds of fixing |
| Hidden | the hidden cases | once the plugin passes its visible ones |
| Real work | a trial build | when the user starts one, never in a sweep |

Let the scores decide the work: a skill that does its job gets its map and its duplicates merged, no more, and a minor failure gets no third try.

## Run a trial build

A trial build tests the plugins on a real project, its planning as much as its code, since every one-line trigger case passed while two builds missed skills mid-task.

- **A fresh session with only the plugins plans and builds it**, from a brief in the user's words that names no technology the skills should choose; the session that set it up only relays the user's own answers.
- **With nobody watching, it is a cloud session on the trial's repository alone**, holding none of the user's credentials, connectors or other projects.
  A headless run on their machine sets `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`, or it can end before its agents do.
- **To show what the plugins are worth, build the same project twice**, with them and with plain Claude and a paragraph of method, and have a reader who does not know which is which count missed requirements and mistakes.
- **Afterwards**, total its cost from its transcripts, file each skill it missed or was misled by, citing file and line, and record each thing it proved, pass or not.
