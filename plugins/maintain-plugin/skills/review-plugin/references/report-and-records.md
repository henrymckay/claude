# Report and record the work

What each commit carries, for one issue as for a sweep, then what a sweep's pull request says and what the repo's records gain.

## The report

- **First, on one screen, only what is the owner's**: the steps the merge leaves them, each parked decision and each one taken unattended and left proposed, with its recommended answer, and the release tag, with the plan's count of what is still unsigned brought up to date.
The detail follows below it, for whoever wants it.
- **Each issue and how it was settled**, with the runs before and after, or that the fix is unproven and the issue open; then the issues left for the next sweep.
- **Every rule dropped, with its reason**, every rule generalised or left for the user, and every doubted rule or general advice kept untested, so the user can restore, settle or cut one; each contradiction settled, with the side that stands; each change to a locked test.
- **Every claim marked re-run or only reported**, findings ranked by what they would change.
- **Every check by name, as done, with what it found, or skipped, with why** — each check `review-project` names, the records among them, and each of `review-plugin`'s, with one line each for the README, each instruction file and each context file — so a check either skill names shows as a gap rather than passing unseen.
- **The net words across skills and references, and each top-level file's count before and after**, with any growth justified, since a sweep that only adds leaves the next reader more to read; and each description's length and plugin's always-on cost, for the next sweep to compare.
- **The cost**, by agent, against the plan's budget for a sweep, with the reason where it went over, and the outside review's against its own.

## The commits

**Commit each skill's fixes separately, with its word count before and after** in the message, taken from `wc` at commit time, not from memory, on every commit that touches a skill.
The next inventory reads it, and one skill's fixes are read together, which is why this overrides `review-project`'s commit per fix.
The coordinating session commits, once the change is through its review.
The message carries `Fixes #<n>` where the fix is proven and settles the whole issue, and `Refs #<n>`, which leaves the issue open, otherwise.

## The records

A plugin repo keeps `review-project`'s records too (The records are true), each created where missing in the user's own repository, and in another's only if asked:

- **`DEPENDENCIES.md`** lists the Claude Code version the hooks were last proved on, the validators and eval tool, each hook's interpreter and the oldest version it supports, any scheduled sweep (by name, never its id in a public repo) and the tracker.
- **`costs.csv`** holds a row per sweep, trial build and outside review, per model, totalled with `choose-model`'s script from the transcripts.
It adds a `source` column to that script's own, since some rows come from `claude plugin eval`'s totals instead, and leaves a figure blank where it is unknown, never an estimate.
- **`verification.csv`** holds a row per Verification line with its dated result, which the plan's claims of proof are checked against.

Each record answers one question and no fact sits in two; a summary across them, such as which requirement stands where, is worked out when asked for, never kept as a map in the plan.

## Findings from an automated review

A commit security review on push, say, goes back to the editor one finding at a time, each fixed after the tester's test fails, or rebutted with one showing the case already refused, weighed by layer:

- **A way past a boundary a skill relies on** (the vendor's isolation as a skill sets it up, a credential's scope) blocks the merge.
- **A weakness in a second layer** is fixed in the sweep where that is cheap and filed where it is not.
- **Before adding to security machinery the plugins carry, ask whether the vendor's own control covers it**, and prefer configuring that: three sweeps of a home-made launcher and guard drew a finding per fix round, and asked about 531 of 2,841 ordinary calls to raise 26 worth asking, until both were removed for Claude Code's cloud sessions and permission controls.
