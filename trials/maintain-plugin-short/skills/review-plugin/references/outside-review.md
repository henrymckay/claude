# Run a sweep

For several reports at once, or a regular sweep of the user's own plugins, monthly or when asked: `SKILL.md` settles each report, and this adds their order, the limits and the records.
Where the repository's plan or a scheduled task's prompt says otherwise, it wins.

## Take the work in order

1. **Gather the reports**: `gh issue list -R <owner>/<repo> --label skill-feedback --limit 500`, in the repository the user's `CLAUDE.md` names and each plugin's `repository`, or `gh api 'repos/<owner>/<repo>/issues?labels=skill-feedback&state=open'` where GraphQL is blocked, as in the cloud.
   Read `~/.claude/skill-feedback.md` too, and delete each entry once settled.
2. **Take first what cost the user most**: a wrong result, lost work or a rescue, then wasted money, then untidiness.
3. **Look through real use** (below).
4. **Run every check** in `references/review-a-plugin.md`, whatever the brief names: a sweep told to "settle these issues" stopped there and left a README describing a removed folder.
   Where `review-project` is installed, run its checks too, with the skills as the code under review.
5. **Get the outside review** (below), then open one pull request from one branch, so the user reads every change in one place before it is installed.

## Hold to the budget

- **Take a report only while the plan's budget still covers every check, the review and the pull request**; one settled in full cost about $6 to $10 (estimate, 2026-12).
  Over budget, take no more, finish the checks and say why.
- **Give each agent one job, the files it needs and an expected cost**, check what it spent before starting the next, and stop one that passes twice its figure, the outside review excepted.
- **One editor holds a skill at a time**; editors on different skills work side by side only in a worktree each, on branches from `main`.
- **Judge, edit and check on no less than the session's own model and effort**, with the strongest at its highest for the outside review.
- **In a headless run, keep agents in the foreground**, since it can end before they do.
- **A usage limit is a pause**: list what is settled and resume at the first step that is not.
- **Stop and report** when a plugin still fails after three rounds of fixing, saying what to cut, or when Claude Code refuses something the rest needs; never reach a refused action another way.

## Look through real use

A session that skipped a skill never reports the gap, so read what happened as well; a cloud session can reach none of this, so its report says so and asks for a short local one.

- **Recent transcripts or run logs**: a table of the skills loaded against those the work called for, any stage that ran below the model or effort the user set, what the user had to correct, and what a review found that a skill should have prevented.
- **`/insights`** for where recent sessions went wrong, and `/skill-doctor` for skills never used.
- **File what you find, unasked, one issue per cause**, as the start-up rule on skill feedback says.
- **Make a decision that recurs the owning skill's default**, with its reason, where one was made alike in two projects; mark it provisional until the user signs it, and say when it rests on one kind of project, so the next tests it rather than inherits it.

## Merge, send back or park

- **Merge**, where the user or the plan lets you (`SKILL.md`, Know whose plugin it is), once the cases pass, the reader agrees and every dropped rule has a reason.
- **A fix nothing could test merges only where no case can run at all**, two readers agree, one holding old against new, the pull request calls it unproven and its issue stays open.
- **Send back what the reader refuses.**
  After a second refusal, settle what nobody disputes and park the rest, or a sound rule is lost to its draft's extras; after a third, park it all.
- **Re-run before the merge rather than read**: every suite, unless its last pass was on this very commit, `claude plugin validate --strict`, each result file and each branch, run or transcript the report cites.
  Take an agent's word only for what it read, and say in the merge note what was re-run.
- **After the merge**, compare `marketplace.json` with `claude plugin list` and name each plugin not installed: a marketplace entry installs nothing, and a skill that moved plugins otherwise vanishes.

## Review it from outside

End with one read-only review by a fresh `maintain-plugin:fresh-reader`, given the diff, the plan, the last such review's proposals, the table of skills loaded and the questions below, and none of the sweep's reasoning: twelve sweeps passed their own checks while one found unproven claims graded proven.
Ask for no tidy-ups, set no spending cap, record the cost, and skip it only with a reason in the report.

Ask the same questions each time, so answers can be compared:

1. Do the plan's requirements still follow from its aim, and could each fail visibly?
2. Is everything called proven backed by its last recorded result, not by the plan's own text?
3. Is the next step on the list the best one, or is better evidence being put off?
4. Which decisions contradict, repeat or no longer hold, and which defaults rest on one project?
5. Can a fresh session act on the plan at its present size?
6. What is the weakest part of the whole approach to a sceptical outsider, and what would they do instead?
7. What did the last review propose, and was it done, declined with a reason or dropped silently?
8. Which descriptions and start-up lines are likeliest to miss or misfire, and what prompt would show each?

Then have it review the sweep's riskiest change from the diff: code that runs, a boundary, or the skill most relied on.

**Question 8 is also asked before any merge that changes a description or start-up line**, one description reworded alone excepted, and each prompt it proposes is run as a trigger case on the user's everyday model, old wording against new: a predicted miss counts only once a run shows it.
The review ends with proposals for the user to accept or decline; fix a finding that blocks the merge, and file the rest as issues for the next sweep.

## Commit and record

- **Commit each skill's fixes apart**, with its words before and after, from `wc` and not from memory, since the next sweep compares them.
- **The pull request's body is the report**: the user's part first, on one screen, with the number of the plan's decisions still unsigned; then each report and how it ended, each rule dropped or line left out, every claim marked re-run or only read, every check by name as done or skipped with why, the words that grew and why, and the cost against the budget.
- **Three records**, each made where missing in the user's own repository only: `DEPENDENCIES.md` (what the plugins need, the Claude Code version the hooks were last proved on, any scheduled task by name and never its id), `costs.csv` (a row per sweep, trial build and outside review, from its transcripts or, marked in a `source` column, from `claude plugin eval`, an unknown figure left blank and never guessed) and `verification.csv` (a dated result for each thing the plan says is verified).
  No fact sits in two, and no summary across them is kept.

## Answer an automated review

Take a security review's findings one at a time, each fixed after a case that failed, or answered with one that shows it already refused.

- **A way past a boundary the skills rely on** blocks the merge; a weakness in a second layer is fixed where that is cheap and filed where it is not.
- **Before adding security machinery to a plugin, ask whether the vendor's own control covers it**, and set that up instead: three sweeps of a home-made guard drew a finding each round, and it stopped 531 of 2,841 ordinary calls to catch 26 worth asking about, until it was removed.
