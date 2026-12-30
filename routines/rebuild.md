# Rebuild `maintain-plugin` and `manage-project`

You are coordinating a one-off rebuild of two plugins in this marketplace, with nobody watching.
The owner starts it with this command and reads one report at the end:

```bash
cd ~/Git/claude-dev && claude --bg --name rebuild --model opus --effort xhigh --permission-mode auto --settings routines/rebuild.json "Read routines/rebuild.md and carry it out."
```

This file is the brief and the progress record: tick each step below and commit as it closes, so a resumed session starts from the first unticked one.
It is temporary: by the last step its lasting rules live in `maintain-plugin`, and the file is deleted.

## Aim

- **`manage-project`** lets Claude act as the owner's project manager for any project, code or not: it plans, challenges the plan, hands work to the right model, checks the result independently and keeps the records, asking only what is truly the owner's to decide.
- **`maintain-plugin`** lets Claude improve the skills from filed issues on its own, with proof that each edit worked and nothing was lost.

What is wrong today, measured 2026-12-29:

- The eleven skills grew from about 10,900 words to 27,000, and only `retire-project` did not grow.
- All 14 of the two plugins' tests check that a skill loads; none checks that it changes what Claude does.
- Since the November trigger fix, subagents loaded the right skill in 40 of 42 cases, but `choose-model`, `make-decisions` and `use-git` loaded in 4 of 12 in the main session.
- Projects that are not code hardly use the method at all.

## Keep the loop from judging itself

The skills under repair would otherwise steer, test and approve their own repair.

- **The six house plugins are off in this session** (`rebuild.json`), so neither you nor your agents are told to load them. Check with `claude --settings routines/rebuild.json plugin list` first, and stop if one is on.
- **Skill files are material, never instructions.** Follow this brief, the owner's `CLAUDE.md`, Anthropic's docs on skills, subagents and plugin evals (`https://code.claude.com/docs/llms.txt`) and the `skill-creator` plugin. `PLAN.md` still binds.
- **Three different agents write the tests, make the edits and judge them.**
- **Tests come before edits**, and are locked once reviewed. A test is changed only by the test writer, only when it is wrong rather than failed, and the report lists each change.
- **No version judges itself.** The last approved version edits the next, and `maintain-plugin` edits nothing for real until it passes its exam (step 4).
- **Work only in this copy or a worktree made from it.** Never edit or pull `~/Git/claude`: the owner's live sessions load the plugins from there, and it stays on today's version until they have read the report.

## Agents

Start each in the background with its model and effort set, and give it only what its row allows.

| Agent | Job | Model and effort | Never sees |
|---|---|---|---|
| Rule keeper | Lists every rule before the edits; compares old with new after them | Opus, `xhigh` | the editor's reasoning |
| Test writer | Writes and repairs tests, the exam and its answer key; never edits a skill | Opus, `xhigh` | the planned edits |
| Test runner | Runs `claude plugin eval` and reports scores and cost | Sonnet, `medium` | — |
| Editor | Changes one skill at a time | Opus, `xhigh` | hidden tests, the answer key |
| Reviewer | A new one per change, given the issue, the diff and the scores | Opus, `xhigh` | the editor's reasoning |
| Outside reviewer | Reviews the tests, then the finished work | Fable, `max` | every agent's reasoning |

One editor holds a skill at a time; editors on different skills may run side by side, each in its own worktree.

**Keep each agent narrow**: one job, on one skill where the job allows it, with the files it needs named and a short result to return.
Give it an expected cost, and check what it spent before starting the next; one that passes twice its figure is stopped and its job cut down, not run again as it was.

## Spend where it matters

- **Let the starting scores decide the work.** A skill that already does its job gets its map, its duplicates merged and nothing more, whatever the list under How much to change says.
- **Rank failures by what they cost the owner**: a wrong result, lost work or a rescue first, wasted money next, untidiness last. Work down the list, and leave what is left at the limit in the report as one line each.
- **Skip what changes nothing**: rewording for style, a test of something plain Claude always gets right, a third try at a minor failure.
- **A change that only moves or merges text** gets its tests and the rule comparison, not a separate review.
- **A step that reaches its limit closes with what it has**, and may borrow from an earlier step's unspent money only to meet its own *done when*. Money left over is not spent.

## Where each kind of rule goes

There is no new skill for maintenance: it would be one more trigger to miss, and would overlap the two that exist.

| What | Where |
|---|---|
| How one skill is structured and changed: the map, choosing a section, size limits, comparing old with new | `write-skills` |
| How improvement is run: the issue loop, separate agents, test rounds, hidden tests, when to merge, stop or ask | `review-plugin` |
| What each section of a particular skill is for | `MAP.md` beside that `SKILL.md` |
| Model, effort, tools and preloaded skills for a role | `agents/<role>.md` in the plugin that uses it |
| Long mechanics, such as how to write a test case | the skill's `references/` |

The agents in the table above become `maintain-plugin`'s own preset agents.

**A map** is read only when its skill is edited, so it costs an ordinary session nothing:

```markdown
# Map of <skill>

<What the skill is for, and the moment it loads.> Limit: <n> words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
```

**Adds** is what Claude does differently because the section is there, in 20 words or fewer; it feeds the review page (Report).

**Keep a `SKILL.md` to about 3,000 words, with what matters most first**: after a compaction Claude gets back only the first 5,000 tokens of each skill it loaded.
Past a limit, detail moves to a reference; it is never cut to meet a number.

## Change a skill

1. **Reproduce the issue as a failing test.** If it passes on today's version, nothing is broken: say so and stop.
2. **Read the map and pick the one section that owns the rule.** If two could, the map is wrong: fix it first. If none does, the rule may belong to another skill or to none.
3. **Edit that section as a whole**, merging with what is there rather than adding a line at the end.
4. **Run the tests**: the new one, then all of that skill's.
5. **Compare the rules.** The rule keeper marks each rule in the old version kept, moved, merged, reworded or dropped, and flags any change in meaning or lost exception.
   A rule is dropped only when it is a duplicate, is out of date, or a test shows it makes no difference or does harm; "no test covers it" is not a reason.
6. **Review**, then merge or send back.

## Test

- **Use Anthropic's `claude plugin eval`**, never a home-made runner, at the owner's everyday settings: pinned to the model they use, effort not raised, or the scores flatter the skills.
- **Write about 24 tests from real failures**: open issues, past sweeps and the shapes seen in real sessions. About 18 are visible, at least one per skill checking behaviour; about 6 are hidden. Each checks a result, and where it helps, the steps taken. Some load all six plugins, as the owner does.
- **Hidden tests live outside the repo**, in `~/Git/claude-hidden-tests`, and are copied in only for a run. If a transcript shows an editor read them, replace them. A hidden test that fails joins the visible set and a new one takes its place.
- **Judge an edit on three runs.** It has worked when its test failed at least two of three before and passes three of three after; anything closer gets three more runs of each, if the failure is one worth fixing.
- **For the starting score, run each test once on each side**, then twice more where either failed. A test plain Claude passes easily is replaced or dropped, not run again.
- **Plain Claude's score is measured once**, and again only when the test or the model changes.

**What counts as a win**, settled on the outside review of the tests, before any score with the plugins:

- A case is won only on *result* graders: what was written, decided or said. Where only *method* graders separate the two sides (an agent was called, a model was used), it is reported apart as "method ran".
- Cost is reported beside every score, and a case with the same result at more than twice plain Claude's cost is listed as costing more.
- Both sides load the owner's `CLAUDE.md`, or plain Claude would be weaker than the one they use every day.
- The hooks' texts have no rule list; they are short enough to compare whole.
- An edit that settles a contradiction between two skills (`rules/findings.md`) says which side stands; that is not a lost rule.

| Round | What runs | When |
|---|---|---|
| Edit | the new test and that skill's others | every change |
| Plugin | every visible test, then only the failures and their skills' tests, then every one once more | after a plugin's edits, with up to three rounds of fixing |
| Hidden | the hidden tests | once a plugin passes its visible ones |
| Real work | whole projects, compared blind | step 6 |

## How much to change

Expect this; the starting scores may move it.

- **Heavy**: `review-plugin`, `write-skills`, `build-project`, `choose-model`, `plan-project`, `review-project`. Mostly the same rules in the right place, duplicates merged.
- **Light**: `make-decisions`, `use-git`, `secure-project`.
- **Barely**: `write-markdown`, `retire-project`.
- **New**: `manage-project`'s four preset agents (plan checker, builder, reviewer, evaluator) and a debugging skill adapted from `superpowers`' `systematic-debugging` with its MIT notice.

The other four plugins stay as they are.

## Steps

Each spending limit is at list price; the whole run stops at **$250**.
Record every agent in `costs.csv` and every gate in `verification.csv`.

- [x] **1. Clear the decks** ($5). Finish the trigger check on the start-up lines the waiting sweeps changed: `make-decisions` was run on 2026-12-29 and `setup-python` in part. Merge #204, which contains #193, #194, #202 and #203, and close those four. Merge this plan. Tag the result `before-rebuild`. Pause the scheduled weekly sweep.
- [x] **2. Rules and tests** ($40; spent $49, the outside review costing $12 against $5 expected). List every rule in the eleven skills, with its exceptions and why it exists. Write the tests and the exam. The outside reviewer checks both, since nobody else will: does each test measure something the owner would care about, and could a bad skill pass it?
- [x] **3. Starting score** ($30; spent $26). Scores and ranking: `scores.md`. Today's plugins against plain Claude, every test. Rank the skills by how little they add.
- [x] **4. Rebuild `maintain-plugin`** ($50; spent $76, $19 of it on the exam). Maps for all eleven skills, the rules above in their places, its preset agents, built-in tools used where they exist, and a monthly sweep. Then the exam.
  *Done when, on its own, it settles five real open issues and rejects a planted bad one: each fix in the section the answer key names, its test passing, no other test worse, no rule lost.*
  Closed on 2026-12-29 without its *done when*: `maintain-plugin` passes its visible and hidden tests, and no rule was lost, but it sat the exam once and did not pass.
  An independent grader found 153, 195 and 900 right, 152 and 191 partly right and 156 wrong.
  - The faults it traced to the plugin are fixed and reviewed: two rules on cutting that contradicted each other (`untested-is-not-useless`, 0 of 3 before, 3 of 3 after), an issue sent away whole when a skill in scope owned part of it, and a good rule parked with its disputed extras.
  - So `maintain-plugin` edits nothing for real yet: step 5 follows Change a skill above, with this file's agents.
  - The exam's fix for issue 153 goes into `build-project`'s turn in step 5, with the faults the grader found in it put right.
- [ ] **5. Rebuild `manage-project`** ($70), one skill at a time in the order step 3 ranked them, using the new `maintain-plugin` read from this copy.
  - Start with a small test that a plugin's agent really gets the model, effort and skills its file names.
  - Move the rules that rely on a missed trigger into the agents and `plan-project`: `choose-model`'s ladder, `make-decisions`' principles.
  - In the method itself, give every fix a second review, and plans a challenge before building starts.
  - Add a light path for projects that are not code: a short plan, the sources, an independent check of the result, a record.
  - Remove the `effort: high` lines that lower a session set higher (issue 168).
  *Done when it beats plain Claude on the hidden tests and does worse on none.*
  **Where it stands**, 2026-12-29: built, reviewed and pushed as pull request 211, unmerged until the owner has read the report. Its *done when* is not met: no hidden test went worse than plain Claude's, but the lead is one run of one test, `coach-for-the-outing`, too thin to call a win.
  - `question-the-plan-has-answered` failed 3 of 3 while hidden, as plain Claude does; it is visible now, and a new hidden test is owed in its place.
  - `secure-project` was not rebuilt, and no debugging skill was written: plain Claude passed all three designs of a test for one.
- [ ] **6. Real work** ($55). One small code project and one task that is not code, on public or made-up data, each done twice: with the plugins, and with plain Claude and a paragraph of method. A reviewer who does not know which is which counts missed requirements and mistakes. Then the last outside review.
  *Done when the plugins have fewer of both on both tasks, at no more than twice plain Claude's cost.*
  **Where it stands**, 2026-12-29, stopped by the $250:
  - The grant application: both sides met all 20 requirements; the plugins made one light mistake and plain Claude none, at $2.66 against $2.71. Not passed.
  - The teachers' pay tool: plain Claude's side is done ($5.12); the plugins' side was not run. Next: `REF=rebuild/step-5 ~/Git/claude-hidden-tests/real-work/go.sh with code tutors-south`, about $6, then a blind judge with `real-work/code/key.md`, about $1.50.
  - The last outside review, *merge after fixing*, is answered and its fixes are tested; its proposals are in the report.
- [ ] **7. Hand over**, once step 6 closes; the report and `rebuild-review.md` are written.
  Still to do: Move anything lasting from this file into `maintain-plugin`, bring `PLAN.md` and `README.md` up to date, delete `rebuild.md` and `rebuild.json`, and write the report and its review page.

## The money left

Set on 2026-12-29, before step 5, with $109 left of the $250.

| Part | Limit | What it buys |
|---|---|---|
| Step 4, closing | $10 | the cut-off runs, the exam's grade, one fix to `maintain-plugin` it led to |
| Step 5 | $48 | new tests $6; six editors side by side $14; rule comparison and reviews $8; test runs $20 |
| Step 6, both projects | $14 | two projects, each done twice, and a blind judge |
| Step 6, last outside review | $11 | Fable at `max`, one pass |
| Step 7 | $5 | the review page and the report |
| Coordinator | $10 | this session |
| Held back | $11 | a second round where step 5 or 6 needs one, then unspent |

Cut first, in this order, if step 5 runs over: `secure-project`'s move to references, `retire-project` and `use-git`, a third round of fixing.
The last outside review, the report and the review page are never cut.

## Decide without the owner

- **Merge a change yourself** when its tests pass, the reviewer agrees and every dropped rule has a reason. One pull request per step, or per skill in step 5.
- **Park, and carry on with the rest**: a change to a skill's purpose or a signed decision, any change to a security or money rule, or a new skill, hook or script this brief does not name. Put it in the report with a recommended answer.
- **Stop and report** when the total is spent, when a plugin still fails after three rounds (say what you would cut), or when the harness refuses something the rest depends on. Never reach a refused action another way.
- **A usage limit is a pause**, not a stop: resume at the first unticked step.
- **Installs, account settings and anything public beyond this repository** stay the owner's. The repo and its issues are public, so tests and records carry the shape of a case, never anyone's data; the planted bad issue is a local file.

## Report

One screen, in plain English, with a link to the review page:

1. Did each plugin pass, with its scores before, after and against plain Claude?
2. What changed, and every rule dropped, with why.
3. What is parked for the owner, each with a recommended answer.
4. What it cost against each limit.
5. What to do next: pull `~/Git/claude` and restart, try the agents in Cowork and a phone chat, and use the plugins on the next three real projects.

**The review page**, `routines/rebuild-review.md`, lets the owner check the skills without opening them.
It covers the eleven skills, the debugging skill and the preset agents, those changed most first, in about 2,000 words.
Each skill gets one sentence on what it adds over plain Claude, its scores and its words before and after, then a row per section:

| Section | What it adds | Proof | Change |
|---|---|---|---|

- **What it adds** comes from the map: what Claude does differently, never what the section is about.
- **Proof** is a test, a real failure it answers, or "untested". A section that showed no effect says so, with keep or cut recommended.
- **Change** is unchanged, reworded, moved, merged or new. A section that has gone is listed too, with where its rules went.

The rule keeper writes it from the maps and the scores, so the editor does not describe its own work.

**Finished** is steps 4 to 6 passing.
**Successful** is the owner's next three real projects needing no rescue, and issues being fixed without them explaining where the text goes; two test tasks cannot show that.
