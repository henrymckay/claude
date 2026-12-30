# Check for drift

Every check a sweep runs on the skills, the instruction files and memory, for `SKILL.md`'s Check for drift; `references/wiring.md` holds the checks on manifests, hooks and suites.

## Take an inventory

Count the words in every `SKILL.md` and reference, skipping folders synced in by other tools, and in the README, each instruction file, `PLAN.md` and each context file.
Measure each description in characters against `write-skills`' limit, and each plugin's always-on cost with `claude plugin details <plugin>@<marketplace>`; the marketplace's total competes for the listing's budget, so a sweep that lets it grow says why.
Compare each skill with the plugin's others, and every count, description length and always-on cost with the last sweep's, in its commit messages and report.
Look first at a skill that grew while the others held steady; a top-level file that grew is itself a finding, since each fix adds a sentence and nobody rewrites the whole.

## Check each skill

- **Description against body, both ways**, and within its character limit (`write-skills`, Write the description).
- **Overfitting**: names, data and edge cases from one project, restated in a domain any reader knows or cut (`write-skills`, Choose what goes in).
- **The default test**: flag each line Claude would follow unprompted, which word counts miss, and keep it unless `write-skills` lets it go (Change a skill, step 5).
- **The claims.** Re-run every code block and library claim as `write-skills` requires, even in skills nobody edited, since a release that removes an API or changes a default breaks one silently.
Check every free-tier limit and price quoted against the vendor's plan page and update its date, since tiers move without a release.
- **The map**, where the repo keeps them: a true row per section, and no two rows, in this skill or a neighbour, adding the same thing.

## Check across skills

- **Duplicates.** Grep for each load-bearing rule's key words across all skills; keep it where it belongs and point there from the rest.
- **Contradictions.** Read neighbouring skills side by side where they meet — a style skill and its counterpart, a skill and the one it layers on.
- **Plugin boundaries.** A skill that points at one in another plugin must still read correctly with that plugin absent, and a toolchain's commands stay in the skill that owns the toolchain, named elsewhere only as that skill's example.
- **Dead cross-references.** Every section or skill named in prose must still say what the pointer claims.
- **Trigger overlap.** Write a handful of the user's typical prompts, plus a few casual phrasings, and say which descriptions claim each.
Two claiming one prompt need a sharper boundary; none claiming it needs a wider description.

## Check the instruction files

- **The always-on skill list matches the skills both ways**, and each entry agrees with that skill's description: where the plugins print one, the list is each plugin's `hooks/context.md`, printed into every session and subagent, and the owner's instruction file where the skills are symlinked; where both exist they carry the same line for a skill.
- **Judge the README, each instruction file, `PLAN.md` and each context file whole against `write-markdown`**, for length and organisation as well as truth, never only the lines a fix touched.
One patched sweep after sweep reads as drip-fed even when every line is true; rewrite it whole from today's repo.
- **Hold each always-on file to a word budget**, the plan's or one the sweep sets and records there, kept as `write-markdown` says; one over it is a finding, and so is a default Claude follows anyway, which costs every session here and stays in a skill (`write-skills`, Change a skill).
- **The README is true**: it lists every skill as its skill describes itself, and its setup, configuration and feedback sections hold against the repo and the plan; a section describing something a `PLAN.md` decision, proposed or signed off, removes is a finding even while the thing still exists.
- **A routine's prompt the repo holds is true** against the repo, the plan and this skill, since one kept only in the scheduled task went stale unseen.
- **`PLAN.md`'s Decisions agree with the skills both ways**; a decision a skill contradicts, or a skill default the plan overrides without saying so, is a finding.
- **What `PLAN.md`'s Verification calls proven is still backed by the last row for it in `verification.csv`**, the repo's or the cited project's, or, for a project older than the records, by its dated milestone note until the next run replaces it, never by the plan's own text; evidence that is only a skill's text, a unit test or a probe shows a design, not a result.

## Check memory

- **Delete a memory that restates a skill rule.** Two copies drift, and memory loses because it is per-machine.
- **Promote a correction the user keeps repeating** into the skill it belongs to, then delete the memory.
