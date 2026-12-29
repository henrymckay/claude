# Map of make-decisions

Settles questions no skill or plan answers, and writes each answer in the plan; loads before a question, an assumption or a proposed decision. Limit: 1,650 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before Claude asks, assumes, proposes or picks between sources that disagree | Triggers; the kinds of call that go to the user | Rules: the body | 85, and 500 characters | `trigger-make-decisions`, `trigger-make-decisions-general` |
| Make decisions | Nothing shown | Neighbouring skills, common mistakes, where a call goes while the ask-first answer is out | Ask-first shape: `write-skills`, Open consistently | 150 | untested |
| Escalate only these | Meant to decide a cheap call without asking; before this edit it still asked where it should decide | What makes a call Claude's own; facts only the user knows; the closed list of what the user decides; what the reply names in work sent in the user's name; what waits with nobody present | The list of outward actions: `plan-project`, Plan with no user present. Data classes: `secure-project`, Classify the data. Confirming a rewrite or a deletion: `use-git`, Push, and `retire-project`, Ask before each step. Filing a skill report: `plan-project`, Plan with no user present. Where the batch comes in a report: `build-project`, Finish the build | 405 | `write-the-call-into-the-plan`, `which-phone-number-wins` |
| Find the precedent | Looks for an earlier answer before asking | Where to look, and when a precedent applies | Making a repeated decision a default: `review-plugin`, Settle an issue | 130 | untested |
| Record it in one line | Meant to put the call in the plan before the reply; before this edit it reached only the chat, three times in three, and so did a case an earlier decision settled | Where the line goes, its form, its mark, when a case joins an earlier decision's line, the check before the reply | The full form of a decision: `plan-project`, Lay it out | 250 | `write-the-call-into-the-plan`, `which-phone-number-wins`, `question-the-plan-has-answered` |
| Report the rest as a count | Gives settled calls as one number, naming only those that change a result | The count line, and what it may not hide | What else the batch lists: `plan-project`, Go from conversation to plan | 75 | untested |
| The principles | Settles a call by a named house reason, not taste | Reasons shared by several skills, one line each; the widest statement of one copy per fact | Naming by the plan's Terms: `plan-project`, Write it for Claude. Shaping for the general case: Decide from the general case | 210 | untested |
| Decide from the general case | Keeps currency in a column, not in names; plain Claude failed this three times in three | How general to build | Ideas not built: `plan-project`, Keep it current | 365 | `shape-the-table-for-the-next-case` |

## To settle when this skill is next edited

- Unattended security questions (MD60, PP160): here a security escalation waits; `plan-project` has no such exception. The owner's to settle.
