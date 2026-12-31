---
name: review-plugin
description: >-
  How to find and mend what is wrong with a plugin in use: a review of the
  whole, several reports worked through, a sweep, or an update undone. Load it
  before the first check of a review, audit or sweep of a skill, plugin or
  marketplace, and before answering "is this plugin still right?", "check the
  skills for drift", "is it ready to share?", "work through the skill
  feedback" or "the update broke it". Not for one change to one skill,
  which is write-plugin's, nor for vetting a plugin to install.
---

# Review the plugin

A plugin goes wrong where nobody reports it: a hook dies unseen, a fact goes stale, a session that missed a skill says nothing.
This finds such faults, works through many reports at once and undoes a bad update; `write-plugin` settles each fault and makes each edit, so load it before the first check.
On another owner's plugin, stop at the findings: change and post nothing unasked (`write-plugin`, Know whose plugin it is).

## Go over the whole of it

Asked to review a skill or plugin, or whether one is still right or ready for others, read every file, then make every check in the next five sections that fits, running it where you can.
Give the findings worst first, each verified or inferred, then each check left out and why.
On the user's own plugin, then settle each as a report (`write-plugin`, Settle what is asked).

## Check the split

Hold every level there is to `write-plugin`, Give each job one home, and to the signs in its `references/draw-the-map.md`:

- **The plugins of a marketplace**: read their manifests' descriptions side by side for a job two of them name or none does.
- **The skills of a plugin**: read the opening lines of their maps side by side, then write a handful of the user's typical prompts and say which descriptions claim each.
- **The sections of a skill**: each does its row's job, all of it and no other section's.
- **What is said twice, or both ways**: grep each load-bearing rule's key words, and read side by side each skill with its references and the skills that meet.
- **Pointers**: each target still says what its pointer claims, a skill that names one in another plugin still reads correctly without it, and a toolchain's commands stay in the skill that owns the toolchain.

## Read the skills

- **Each description against its body, both ways**.
- **What has gone out of date**, in skills nobody edited too: re-run every command and code block, and check each version, price, limit and tool name at its source today, since a release or a vendor breaks one silently.
- **Rules overfitted to one project**, and general advice, which is listed and stays (`write-plugin`, Choose what it holds).
- **What grew while the rest held steady**: compare each file's word count, each description's length and each plugin's always-on cost (`claude --plugin-dir <plugin folder> plugin details <plugin>`) with the last review's, since each fix adds a sentence and nobody rewrites the whole.
- **Stale or conflicting instructions** that `/doctor prompt-audit <folder>` finds, each a lead to verify.
- **What a new everyday model no longer needs**: when it changes, run each kept case without the plugin, propose for removal each rule that `write-plugin`, Choose what it holds, then lets go, and name each rule no case reaches as unchecked.

## Run the wiring

A hook, an agent or a link can read well and not work.

- **Every manifest validates**: `claude plugin validate --strict` on the marketplace and on each plugin, every plugin folder listed in `marketplace.json`, every skill in exactly one plugin.
- **Maps and pointers land, and no `SKILL.md` or description is over its limit**: `python3 "${CLAUDE_PLUGIN_ROOT}/skills/write-plugin/scripts/check_skill.py" <plugin folder>`, with `--needs-map <plugin folder>` after it on the user's own, where a missing map is a fault; it also prints the word counts and description lengths.
- **Each hook runs**: pipe the start-up script a `SessionStart` and a `SubagentStart` input (`{"session_id":"x","hook_event_name":"SubagentStart","agent_id":"a"}`) and read what it prints, the second as valid JSON.
  Past 10,000 characters Claude Code hands over a file path instead.
  A prompt hook is checked by the message that should trip it.
- **The rules reach a subagent**, which loads `CLAUDE.md` but no session-start output: in an empty folder, run `claude -p` with `--setting-sources project,local` and a `--plugin-dir` for each plugin, so that nothing installed masks the result, and have a general-purpose subagent list the headings it sees.
  Each list and any shared text appear once in the session and once in the subagent, with one plugin and with all.
- **Shared text is one file**: where several plugins carry a copy, `cmp` the copies, and check any map of plugins to skills against the folders.
- **Each agent gets what its file names**: Claude Code silently ignores a field it does not know, so after a change read the tools, skills, model and effort in one agent's transcript.
- **No agent or skill of the user's own sets a model or an effort**: `grep -rnE '^(model|effort):' --include='*.md' <plugin folder>/agents <plugin folder>/skills` finds none in a frontmatter.
- **Each plugin changed since its last release has a higher `version`**, the same in `plugin.json` and any marketplace entry that states it (`claude plugin tag --dry-run` shows whether).
- **Every symlink resolves or dangles on purpose**, no sync-conflict copy (`name 2.ext`) sits in the tree, and `.gitignore` covers editor folders, caches and OS files.
- **Reports can be filed**, where the plugin collects them: the `skill-feedback` label exists on its repository and `gh issue list` works there.

## Hold the other files against today's repository

- **The start-up lists match the skills and their descriptions both ways**, and an instruction file (`CLAUDE.md` or one that stands in for it) repeats nothing a plugin prints, unless it is the copy for a machine without the plugins, which then says the same.
- **The README, each instruction file, the plan and each start-up text, judged whole** for length and order as well as truth, never only the lines a fix touched: one patched time after time reads as drip-fed though every line is true.
  A section describing something the plan removes is a fault even while the thing still exists.
- **Each always-on file keeps to its word budget**, the plan's or one set now and recorded there, and holds nothing Claude does unasked, which every session would pay for.
- **The plan's decisions agree with the skills both ways**, and what it calls proven rests on a recorded, dated result: a skill's text, a unit test or a probe shows a design, not a result.
- **A scheduled task's prompt kept in the repository is still true**; one kept only in the task went stale unseen.
- **Memory restates no skill**: delete one that does, since memory stays on one machine, and move a correction the user keeps repeating into the skill it belongs to.

## Look through real use

A session that skipped a skill never reports the gap, so read what happened as well; a cloud session can reach none of this, so its report says so and asks for a short local one.

- **Recent transcripts or run logs**: a table of the skills loaded against those the work called for, any stage that ran below the model or effort the user set, what the user had to correct, and what a review found that a skill should have prevented.
- **Claude Code's own audits**, as leads to verify: `claude -p "/skill-doctor"` for skills never used, whose description does not fire or which nobody needs, and `/insights`, which the user runs, for where recent sessions went wrong.
- **A trial build**, where the user starts one to try the plugins on a real project: read `references/trial-build.md` first.
- **A decision made alike in two projects** becomes the owning skill's default, with its reason, marked provisional until the user signs it; say when it rests on one kind of project, so the next tests it rather than inherits it.

## Run a sweep

For several reports at once, or a regular sweep of the user's own plugins, monthly or when asked; where the repository's plan or a scheduled task's prompt says otherwise, it wins.

1. **Gather the reports**: `gh issue list -R <owner>/<repo> --label skill-feedback --limit 500`, in the repository the user's `CLAUDE.md` names and each plugin's `repository`, or `gh api 'repos/<owner>/<repo>/issues?labels=skill-feedback&state=open'` where GraphQL is blocked, as in the cloud.
   Read `~/.claude/skill-feedback.md` too, and delete each entry once settled.
2. **Look through real use**, and file what you find, unasked, one issue per cause, as the start-up rule on skill feedback says.
3. **Settle first what cost the user most**: a wrong result, lost work or a rescue, then wasted money, then untidiness.
4. **Make every other check above**, whatever the brief names: a sweep told to "settle these issues" stopped there and left a README describing a removed folder.
   Have a `develop-plugin:fresh-reader` read each plugin whole, told which checks are already made, and where `review-project` is installed run its other checks too, with the skills as the code under review.
5. **Test in rounds**: once a skill's edits are all in, its own cases; once a plugin's are, every visible case, then only the failures and their skills' cases, up to three rounds of fixing by default (2026-12), since each is a paid run, then every one once more; then the hidden cases.
   Let the scores decide the work: a skill that does its job gets a map and its duplicates merged, no more, and a minor failure that outlasts a fix is reported, not chased.
6. **Get the outside review** by `references/outside-review.md`, then open one pull request from one branch, so the user reads every change in one place before it is installed.

## Hold to the budget

- **Take a report only while the budget, the plan's or one you state before starting, still covers every check, the review and the pull request**; one settled in full cost about $6 to $10 (estimate, 2026-12).
  Over budget, take no more, finish the checks and say why.
- **A usage limit is a pause**: list what is settled and resume at the first step that is not.
- **Stop and report** when a plugin still fails after its last round of fixing, saying what to cut, or when Claude Code refuses something the rest needs.

## Run the agents

- **Give each one job, the files it needs and an expected cost**, check what it spent before starting the next, and stop one that passes twice its figure by default (2026-12), which allows for a poor estimate but not a runaway, the outside review excepted.
- **One editor holds a skill at a time**; editors on different skills work side by side only in a worktree each, on branches from `main`.
- **Judge, edit and check on no less than the session's own model and effort**.
- **Where `develop-plugin:fresh-reader` cannot start**, as where the plugin is not loaded, give a general agent the text of `agents/fresh-reader.md`, with the plugin's real path in place of the variable, and `write-plugin` to read first; where no agent can, say that one session edited and judged.
- **In a headless run, keep agents in the foreground**, with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` as backstop, since the run can end before they do.

## Merge, send back or park

- **Merge**, where the user or the plan lets you (`write-plugin`, Know whose plugin it is), once the cases pass, the reader agrees where one is due (`write-plugin`, Prove it) and every dropped rule has a reason.
- **A fix nothing could test merges only where no case can run at all**, two readers agree, one holding old against new, and the pull request calls it unproven.
- **Send back what the reader refuses.**
  After a second refusal, settle what nobody disputes and park the rest, or the sound part is lost with the disputed; after a third, park it all.
- **Answer a security review one finding at a time**, each fixed after a case that failed, or answered with one that shows it already refused.
  A way past a boundary the skills rely on blocks the merge; a weakness in a second layer is fixed where that is cheap and filed where it is not.
- **Before the merge, re-run** every suite, unless its last pass was on this very commit, and `claude plugin validate --strict`, and open each result file, branch, run or transcript the report cites.
  Take an agent's word only for what it read, and say in the merge note what was re-run.
- **Name each step the merge leaves the user**: a restart for a changed hook, agent or start-up text, a new link for a renamed instruction file, the release tag, and an install for an added plugin or a moved skill, since a marketplace entry installs nothing and the skill otherwise vanishes.
  After it, compare `marketplace.json` with `claude plugin list` and name any not installed.

## Record the sweep

- **Commit each skill's fixes together and apart from other skills'**, not one per fix as `review-project` asks, so that they are read as one, with its word count before and after, from `wc` and not from memory.
- **The pull request's body is the report** (`write-plugin`, Report), the user's part on one screen with the number of the plan's decisions still unsigned, then the view of any plugin the sweep reworked (`write-plugin`, Show the finished plugin).
  It adds every claim marked re-run or only read, every check by name as done or skipped with why, the cost against the budget, the outside review's apart, and, for the next sweep, each size that Read the skills compares, with why any grew.
- **Three records**, each made where missing in the user's own repository only: `DEPENDENCIES.md` (what the plugins need, each hook's interpreter with the oldest version it supports, the Claude Code version the hooks were last proved on, the tracker, any scheduled task by name and never its id), `costs.csv` (a row per model for each sweep, trial build and outside review, from its transcripts or, marked in a `source` column, from `claude plugin eval`, an unknown figure left blank and never guessed) and `verification.csv` (a dated result for each thing the plan says is verified).
  No fact sits in two, and no summary across them is kept.

## Undo a bad update

1. **Check that the update is the cause**: what broke works on the version before it and fails on this one.
   If not, settle it as a report.
2. **Put it back first, and mend it afterwards**: revert with a new commit, never a rewrite of history, and run the kept cases to show the old behaviour is back.
   Say what else the revert takes out, and bring back what still holds.
3. **Ship the revert under a new, higher version**, never the old string, and name the user's steps: `claude plugin update <plugin>@<marketplace>` and a restart, or an earlier release to pin meanwhile.
4. **Settle again the report the update answered**, reopened with its failure as new evidence.

On another owner's plugin, do step 1, then give the user the earlier version to pin, or `claude plugin disable`, and what to report.
