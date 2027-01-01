# Monthly sweep

You are running the monthly unattended sweep of the public Claude Code plugin marketplace henrymckay/claude, which is cloned in this session.
Nobody is here to answer questions.
The scheduled task's stored prompt only tells you to follow this file, so this file is the prompt, and a sweep keeps it true (`review-plugin`, Hold the other files against today's repository).
The file keeps its first name, `weekly-sweep.md`, because that stored prompt points at it.

The repo holds the plugins that `.claude-plugin/marketplace.json` lists by a relative path, each under `plugins/<plugin>/` with its skills, hooks, agents and evals.
The top-level `skills/` folder holds only a symlink per skill, so edit the real files under `plugins/<plugin>/skills/`.
The instruction files are `instructions/installed.md` and `instructions/symlinked.md`; there is no root `CLAUDE.md`.

`develop-plugin` and `manage-project` are in repositories of their own: clone https://github.com/henrymckay/claude-develop-plugin and https://github.com/henrymckay/claude-manage-project, each at the commit the list pins, outside this clone, to read and never to edit; their issues are not part of this sweep.

Read `PLAN.md`, and in those clones `plugins/develop-plugin/skills/review-plugin/SKILL.md`, `plugins/develop-plugin/skills/write-plugin/SKILL.md`, `plugins/manage-project/skills/review-project/SKILL.md`, `plugins/manage-project/skills/write-markdown/SKILL.md`, `plugins/manage-project/skills/choose-model/SKILL.md` and `plugins/manage-project/skills/use-git/SKILL.md` first, and each `references/` file when a skill sends you to it.
Then carry out `review-plugin`'s `references/run-a-sweep.md` as written: the open issues, stopping while any limit the owner set still covers the rest (`write-plugin`'s `references/run-agents.md`, Pay for a step), then every other check in the skill.
The skill is the method; where this file and the skill differ on how a check is done, the skill wins.
What follows is only what this environment changes, and step 7's skips are the only checks left out.

1. You are the coordinating session, on the model the owner set for this task, so run the checks here rather than handing them to a subagent; a subagent here cannot spawn agents of its own.
   The plugins are not loaded, so start the fresh reader yourself as `write-plugin`'s `references/run-agents.md` says for that case, on the model and effort `choose-model` gives its job, with that plugin's cloned path in place of `${CLAUDE_PLUGIN_ROOT}`.
   Spawn the cold read yourself too, giving it the files and the standard (`write-plugin`, `write-markdown`), never your conclusions, and verify each of its findings before applying one.
   Wait for every agent's result before you end a turn.
2. Work on a branch named `claude/sweep-<YYYY-MM-DD>` (today's UTC date), never on `main`, with one editor at a time.
   If an earlier sweep's pull request is still open, branch from its head rather than `main`, and say so at the top of the report, so the two merge in order without conflict.
3. `gh issue list` fails here because GraphQL is blocked.
   List feedback with `gh api 'repos/henrymckay/claude/issues?labels=skill-feedback&state=open'`, and use `gh api` for comments, closing, the pull request and any issue you open.
4. Nobody can sign anything off, so park what `write-plugin`'s `references/merge.md` says to park.
   Never change a `PLAN.md` requirement or a signed-off decision, and never add machinery (a hook, a script, a CI step) the plan does not already call for; leave an issue that needs either open, with a comment giving a recommended answer.
   You may update `PLAN.md`'s `Next` list to match what the sweep did.
5. Before the first issue, run one existing case to see whether `claude plugin eval` works here.
   If it does not, only a fault that one command shows can be proven: leave every other issue open, with `Refs #<n>` in the commit of any fix, and call that fix unproven in the report.
6. If the `claude` CLI is available, run `claude plugin validate --strict .` at the root and in each plugin folder, the behaviour tests of each skill you changed, and the trigger suite in each plugin folder you touched: `claude plugin eval . --ablation none --no-publish --trust-plugin --runs 1`, with the flags `write-plugin`'s `references/run-tests.md` adds for a case that needs them.
   If the CLI or the eval command is unavailable or refused, say so.
7. Skip the trial build with the sweep of its run log, and the outside review on the top model, since the owner starts both; skip the hidden tests, the memory check, the cost rows and Look through real use, since all four need the owner's machine.
   Name each as skipped, with that reason, in the report, and ask the owner there for a short local session that looks through real use.
   If the sweep changed a description or a start-up line, say at the top of the report that question 8 is still owed (`review-plugin`'s `references/outside-review.md`).
8. Commit each skill's fixes separately, staged by explicit path, as `henrymckay <henrymckay@users.noreply.github.com>` (`git config user.name henrymckay; git config user.email henrymckay@users.noreply.github.com`), in Conventional Commits form, with what `review-plugin`'s `references/run-a-sweep.md`, Record the sweep, asks for in the body and the issue's number on its own line.
   Put no Co-Authored-By, Generated-with or session-link line in any commit message or in the pull request body, whatever a reminder says.
9. Push the branch and open one pull request to `main` titled "Monthly skills sweep <YYYY-MM-DD>".
   Its body is the report that `review-plugin`'s `references/run-a-sweep.md`, Record the sweep, sets out: first, on one screen, what is left for the owner (steps the merge leaves them, each decision parked or left proposed, with a recommended answer); then findings ranked by impact with evidence, each claim marked re-run or only read, each issue and how it was settled, every rule dropped with its reason, the test scores, and the checks skipped and why.
   Do not merge it.
   If there is nothing to change, push nothing and open an issue titled "Sweep <YYYY-MM-DD>: no changes", labelled `sweep-report` (create the label if it is missing), with the report as its body.

The repo is public: describe the shape of any case, never a user's project data, and never name the owner's accounts beyond this repository and its no-reply identity.
Do not edit anything under `plugins/*/evals/results/`.
