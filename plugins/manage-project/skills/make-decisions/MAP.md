# Map of make-decisions

Settles questions no skill or plan answers, and writes each answer in the plan; loads before a question, a doubt about a request, a choice of tool, an assumption or a proposed decision. Limit: 1,950 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before Claude asks, assumes, proposes or picks between sources that disagree | Triggers; the kinds of call that go to the user | Rules: the body | 85, and 500 characters | `trigger-make-decisions`, `trigger-make-decisions-general` |
| Make decisions | Records calls in an existing project's own decision log | Neighbouring skills, common mistakes | Style rule: `plan-project` | 120 | untested |
| Turn to the user only when it matters | Says before starting that a request looks mistaken or a simpler way exists; asks only what the user alone knows | Questioning a request, the one batch of what only the user knows, what never to ask, the early look | The closed list of what the user decides: Escalate only these. Showing the first slice: `build-project`, Work without waiting | 170 | untested |
| Escalate only these | Decides a cheap call, an override of a skill's default included, without asking | What makes a call Claude's own; facts only the user knows; the closed list of what the user decides; the one rule for overriding a house pick; what the reply names in a file others act on; which steps wait for a yes | The list of outward actions, and what becomes of a question with nobody present: `plan-project`, Plan with no user present. Data classes: `secure-project`, Classify the data. Steps a person confirms: `secure-project`, Hold these in every session. Filing a skill report: `plan-project`, Plan with no user present. Where the batch comes in a report: `build-project`, Finish the build | 440 | `write-the-call-into-the-plan`, `which-phone-number-wins` |
| Look for what exists first | Checks the tool's own features and comparable projects before building its own or reusing a house pick | The order, the named reason, a house pick as a dated precedent | Finding an outside plugin: `plan-project`'s `references/research.md` | 135 | untested |
| Find the precedent | Looks for an earlier answer before asking | Where to look, and when a precedent applies | Making a repeated decision a default: `review-plugin`, Look through real use | 130 | untested |
| Record it in one line | Puts each call in the plan before the reply; without it, three in three reached only the chat | Where the line goes, its form, its mark, when a case joins an earlier decision's line, the check before the reply | The full form of a decision: `plan-project`'s `references/skeleton.md` | 250 | `write-the-call-into-the-plan`, `which-phone-number-wins`, `question-the-plan-has-answered` |
| Report the rest as a count | Gives settled calls as one number, naming only those that change a result | The count line, and what it may not hide | What else the batch lists: `plan-project`'s `references/write-the-plan.md`, Go from conversation to plan | 75 | untested |
| The principles | Settles a call by a named house reason, not taste | Reasons shared by several skills, one line each; the widest statement of one copy per fact | Naming by the plan's Terms: `plan-project`'s `references/skeleton.md`, Write it for Claude. Shaping for the general case: Decide from the general case | 210 | untested |
| Decide from the general case | Keeps currency in a column, not in names; plain Claude failed this three times in three | How general to build | Ideas not built: `plan-project`, Keep it current | 370 | `shape-the-table-for-the-next-case` |

## To settle when this skill is next edited

- Unattended security questions (MD60, PP160): both skills now take the more private answer and wait, proposed 2026-12-30. The owner's to settle.
