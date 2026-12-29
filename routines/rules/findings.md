# Contradictions and duplicates the rule keepers found

Input to the edits: each is settled when its skill is changed, in the skill that owns the rule.

## `review-plugin`, `write-skills`

Contradictions:

- RP69 runs the builder in the background; `choose-model` and `review-project` say foreground.
- RP100 runs trigger cases on the building model; `choose-model`'s ladder says `haiku`.
- RP21 reads the feedback repository from `plugin.json`; `feedback-issues.md` tries the user's `CLAUDE.md` first.
- RP199 gives `costs.csv` a source column; `choose-model`'s columns omit it.
- RP32 never decides unattended; `make-decisions` and `plan-project` proceed on the recommended answer.
- WS73 lets a raised, proposed override apply; `make-decisions` and `plan-project` want sign-off.
- WS26 says the description is all Claude sees; WS44 says the context line is always in view.
- WS55 requires a caveat that `review-plugin` lacks (RP8).
- RP192 commits per skill; `review-project` commits per fix (a declared override).
- Softer: RP36 promotes decisions only proposed, where `make-decisions` calls that a hint; WS81 assumes skill edits mid-project, which the feedback hooks forbid.

Duplicates to merge:

1. One copy per rule: WS63, RP129, `make-decisions`.
2. The default test: WS60, RP128, `write-markdown`.
3. A README describing something removed: RP154, `review-project`.
4. Whole-file judgement and word budgets: RP148, RP150, `write-markdown`, `review-project`.
5. The handing session spawns the cold read: RP189, `review-project` twice, `choose-model`.

Unclear: RP123, "neighbours" is undefined for a README, `PLAN.md` and instruction files.

## `plan-project`, `make-decisions`, `write-markdown`

Contradictions:

- PP139 makes a skill override a proposed decision; MD56 and `build-project` make it a question or a stop.
- PP148 batches proposals, assumptions and ideas; MD61 batches escalations plus a count.
- PP160 has an autonomous run take every recommended answer; MD60 and `secure-project` make security wait.
- PP161 builds on proposed decisions; `secure-project` wants a signed one for private data.
- PP170 and `build-project` make three claims on the final report's first lines.
- PP26 and PP28 fill another method's gaps; `manage-project`'s context file stands down.
- PP30 renumbers requirements, which breaks the line ids in `build-project`'s `verification.csv`.
- PP83 plans on Opus unless the user says; `choose-model` gives `fable` the hardest designs.
- MD49 decides small unprecedented calls; `review-project`'s Fix waits.
- MD57 escalates precedents that disagree; `build-project` picks one.
- WM57 has docstrings carry the why; `write-python` allows a summary and fields only.

Duplicates to merge:

1. Outward actions: PP164, MD53, `build-project`, `review-project`.
2. The Opus hand-off: PP83 to PP89, `choose-model`.
3. Outside plugins: PP103 to PP107, `shared.md`, `secure-project`.
4. One name per concept: PP172, MD25, `build-project`.
5. A pointer, not a copy: PP177, MD22, `write-skills`.

Gaps: MD1's description omits the escalation in MD56; PP141 adds a type of question (costly, purpose unclear) that MD51's "only these" list lacks.

## `build-project`, `choose-model`

Contradictions:

- BP161 (`evaluate.md`) has the milestone subagent wait on the evaluator; BP59, BP98 and CM43 have the handing session spawn it.
- BP182 takes a round's cost from the Agent usage line; BP101 and CM56 take it from the script.
- BP60 against BP81 and BP88: on the full path the subagent does step 7 before the reviews.
- BP29, BP150 and `plan-project` each claim the report's first lines.
- BP39's small path drops a security review that `secure-project`'s Review it requires.
- BP220 loads rules that `secure-project` keeps to user settings only.
- BP17 asks which method leads; `manage-project`'s context file stands down.
- CM17 runs trigger cases on `haiku`; `review-plugin` on the building model.
- CM31 runs a stage in the foreground; `review-plugin` runs its builder in the background.
- CM62 against CM43: the evaluator's cost lands in no recorded row.

Duplicates to merge:

1. The handing session spawns the reviewers: CM43, BP59, BP98.
2. The foreground hand-off and its brief: CM31, CM34, CM41, BP53, BP57, BP58.
3. Name the command, or "not run": BP112, BP113, BP149.
4. `costs.csv`: CM55, BP118, BP151.
5. What an unattended run is not given: BP48, BP210 to BP214.

Unclear: who runs the full-size check on the full path (BP88); how the small path records milestone costs (BP108).

## `review-project`, `secure-project`, `use-git`, `retire-project`

Contradictions:

- UG30, SP50 and SP137 allow a force-push or a history rewrite on sign-off; the settings template denies both outright (SP166, SP169). SECURITY: the owner's to settle.
- SP24 lets private data sit in a private repository; SP31 keeps it out. SECURITY: the owner's to settle.
- SP128 puts the template in user settings only; `unattended.md` merges it into `local-run.json`. SECURITY: the owner's to settle.
- SP148 asks for a security review of any served surface or outside call; `build-project`'s small path drops that agent (BP39). SECURITY: the owner's to settle.
- SP75 confines a session that reads untrusted text; `plan-project`'s research and `review-plugin`'s feedback work do not mention it.
- RV13 runs a reviewer in the foreground; `review-plugin`'s builder runs in the background.
- RV87 marks every autonomous decision *(proposed)*; `plan-project` and `make-decisions` also use *(by precedent)*.

Duplicates to merge:

1. The "ask first" opening: RV12, SP11, UG7, RT11 and others.
2. A claim names its command and output: RV80, RT34, `build-project`.
3. The mechanics of a hand-off: RV13 to RV17, `choose-model`, `build-project`, `plan-project`.
4. Confirming a rewrite or a deletion: UG30, SP137, SP138, RT20, `make-decisions`.
5. The records checks: RV62 to RV67, `build-project`.

Unclear: SP143, confirm before changing hooks or CI, or only report it; RT24, whether taking down a served surface counts as reversible; RV86, whether autonomous mode leaves the precedent-settled calls RV82 fixes.
