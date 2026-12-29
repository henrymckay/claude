# What became of the rules in `write-skills` and `review-plugin`

Every rule in `write-skills.csv` (WS) and `review-plugin.csv` (RP) that did not stay as it was, by id.
A rule not listed is kept in its skill, at most reworded without a change of meaning or under a new heading.
Temporary, like the rest of this folder.

## New headings

- `write-skills`: Structure the body is split into **Choose what goes in** (WS60 to WS63, WS70 to WS73, WS77, WS80 to WS85), **Word each rule** (WS65 to WS69, WS74 to WS76, WS78, WS79) and **Structure the body** (WS58, WS59, WS64, WS86); Split the principle from the language is now **Split off a reference** (WS87, WS95, WS99 to WS101).
- `review-plugin`: Work the feedback is now **Settle an issue** (RP19 to RP36); Adapt review-project is spread over the places named below.

## Moved to another file

| Rules | From | To | Why |
|---|---|---|---|
| WS88 to WS94, WS96 to WS98 | `write-skills` | its `references/split-by-language.md` | Fixed wording needed only when a skill is split |
| RP28 | Work the feedback | `references/report-and-records.md`, The commits | It is a commit rule; `Refs #<n>` is added for a fix not proven |
| RP103 | Review it from outside | Merge, park or stop, in the skill | It is a condition of merging, and now holds for one issue's fix as well |
| RP12, RP13, RP157 to RP170, RP181, RP182 | `review-plugin` | `references/wiring.md` | Commands needed only while checking the wiring; the skill lists every check by name |
| RP141 to RP147 | Check the instruction files | `references/wiring.md` | About what each wiring needs |
| RP171 to RP180 | Check the wiring | `references/behaviour-tests.md`, Run the trigger suites | How a case is written and run |
| RP191, and RP190 for a gap probe | Adapt review-project | `references/behaviour-tests.md`, Pin the settings | Which model runs a test; the cold read's `sonnet` stays in the skill |
| RP37 to RP51 | Run a trial build | `references/trial-build.md` | Never part of a sweep; RP16 is stated there and in Test in rounds |
| RP52 to RP65 | Check the coverage map | `references/coverage-map.md` | Only a plan that keeps a map needs it; the skill still says to re-read it whole each sweep |
| RP88, RP90 to RP102, RP104 to RP111 | Review it from outside | `references/outside-review.md` | The reviewer's brief and the evidence for it (RP86); who runs it, when and why stay in the skill |
| RP73, RP75 to RP79, RP81 to RP85, RP192 to RP202 | Run the sweep; Adapt review-project | `references/report-and-records.md` | What the report, commits and records hold; what to do at the budget (RP82) is in Run the sweep |
| RP185, RP186 | Adapt review-project | Check each skill, in the skill | They are checks of each skill |
| RP187 to RP189 | Adapt review-project | Run the sweep, in the skill | They are steps of a sweep |

## Merged

| Rules | Into | Why |
|---|---|---|
| WS23 | WS14 | The example joins its rule |
| WS82 | WS63 | One rule: grep first, then extend the copy that exists |
| RP17, RP18, RP33, RP34 | Settle an issue, step 1 and the wrong/right pair | Four wordings of "run the case before and after" |
| RP66 | Run the sweep's opening and RP201 | The order of a sweep is stated once, and the report shows each step by listing every check |
| RP70 | RP15 | Both say that every check runs |
| RP151 | RP150 | A default in an always-on file is a finding beside its word budget |
| RP195, RP196 | one line in `references/report-and-records.md` | The count and its reason belong together |

## Reworded in meaning

| Rules | Now | Why |
|---|---|---|
| WS4, RP5 | The descriptions name the new sections; trial builds and the coverage map are left out of `review-plugin`'s | They moved to references |
| WS59 | The skill's main job comes first, then order by dependency | Only the first 5,000 tokens return after a compaction |
| WS60 | A choice only the owner could make goes in without a test | No run could guess it |
| WS13 | "No rule without a failing test first" is no longer among the advice refused | The issue loop now asks for that test |
| RP24 | The report is judged before any test: its evidence, the rule it wants changed with its reason, and neighbours that say the opposite | A test written to a wrong request fails, then passes |
| RP25 | Five outcomes, "Not broken" added | An issue whose test passes today must end somewhere |
| RP30 | Won't fix also covers a request that is wrong or undoes a rule whose reason still holds | Such a request would otherwise be built |
| RP33 | Where no case can run at all, a fix may merge once the rule comparison and the reviewer agree, called unproven, and the issue stays open | Reading the new wording never closed an issue |
| RP34 | The old wording is run first, not only where cheap; three passes of three under the failure's load mean nothing is broken, and without that load the issue stays open. A fault one command shows needs only that command, before and after | It is the proof that the edit did the work, and one clean run proves nothing against a real failure |
| RP82 | Kept: a sweep over budget says why. Added: it stops taking issues while the budget still covers the checks, the review and the pull request, and over budget it still finishes the checks and the re-run | Issues settled in full would otherwise use up the money for the checks |
| RP67, RP70 | A coordinating session with separate agents to list, test, edit and judge, instead of one builder; the four that judge or write run at `xhigh`, above `choose-model`'s rung for skill edits | Nobody judges their own work |
| RP71, RP72 | A fresh test runner re-runs the suites; the coordinating session validates, opens each result file and cited artefact | The suites are re-run by someone who did not edit, which is what the rule was for |
| RP89 | None of the six agents loads this skill, not only the outside reviewer | The same effort line would lower the others too |
| RP10 | `review-project` runs in a sweep, not for one issue | One issue is not a review of the whole repo |
| RP75, RP76 | The finding goes to the editor, who may touch a hook or the manifest only when the finding is about it; the test writer writes its test | No agent could fix one otherwise |
| RP116 | A changed agent file owes a restart too | The plugin now ships agents |
| RP123 | A skill is compared with the plugin's others, and every file with its own last count | "Neighbours" meant nothing for a README |
| RP189 | The coordinating session always spawns the cold read | It now always hands the checks over, or does them itself |

## Dropped

No rule is dropped.
Four pieces of evidence went, their rules staying: the skill names in WS42, WS43 and WS51 and the issue number in RP79, since a general skill names no project and a reader elsewhere cannot open the issue.
RP29, RP82, RP84, RP123 and RP150 lost part of their meaning in the first draft and have it back.

## Contradictions settled

| Contradiction | Which side stands |
|---|---|
| RP69, builder in the background; `choose-model` and `review-project` say foreground | Each in its case: background while a person is present, foreground in a headless run, which can end before a background agent does. `choose-model` still says "every time" and needs the same exception. |
| RP100, trigger cases on the building model; `choose-model` says `haiku` | RP100. `haiku` only grades. `choose-model`'s ladder still lists trigger evals and needs the change. |
| RP21, the repository in `plugin.json`; the feedback hook tries the user's `CLAUDE.md` first | The hook. The sweep now reads both places. |
| RP199, a `source` column; `choose-model` omits it | RP199, for a plugin repo, whose rows do not all come from the script. |
| RP32, never decided unattended; `make-decisions` and `plan-project` proceed | RP32 for what is parked (purpose, a plan decision, policy, security, money, a new skill, hook or script); the other side for every smaller call. |
| WS73, a proposed override applies; `make-decisions` and `plan-project` want sign-off | Sign-off while the user is present; with nobody present it is built on and left proposed, as the shared start-up text says. |
| WS26, the description is all Claude sees; WS44, the start-up line is always in view | WS44. WS26 now names both. |
| WS55, every skill carries a caveat; `review-plugin` has none (RP8) | RP8. WS55 now excepts a review skill whose opening says what it does with another owner's work. |
| RP192, a commit per skill; `review-project` a commit per fix | RP192, still a declared override. |
| RP36, a decision proposed alike in two projects is promoted; `make-decisions` calls it a hint | RP36, marked provisional until somebody signs it. |
| WS81, a rule added mid-project; the hooks forbid editing mid-task | The hooks, which now say "only through `review-plugin`", since one issue can be settled outside a sweep. WS81 speaks of a rule that answers one incident. |

The duplicates that `findings.md` lists with `make-decisions`, `write-markdown`, `review-project` and `choose-model` are left for those skills' own edits.

## For the owner

- `secure-project` (SP75) confines a session that reads untrusted text; working through issues that others can write does not mention it. A security rule, so not changed.
- `README.md`, `DEPENDENCIES.md` and `PLAN.md` still call the sweep weekly.
