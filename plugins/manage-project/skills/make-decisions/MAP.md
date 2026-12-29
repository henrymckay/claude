# Map of make-decisions

Settles questions no skill or plan answers; loads before a question, an assumption or a proposed decision. Limit: 1,650 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before Claude asks, assumes or proposes | Triggers | Rules: the body | 85 | `trigger-make-decisions`, `trigger-make-decisions-general` |
| Make decisions | Nothing shown | Neighbouring skills, common mistakes | Ask-first shape: `write-skills`, Open consistently | 210 | untested |
| The principles | Settles a call by a named house reason, not taste | Reasons shared by several skills, one line each | Naming by the plan's Terms: `plan-project`, Write it for Claude | 290 | untested |
| Decide from the general case | Keeps currency in a column, not in names; plain Claude failed this three times in three | How general to build | Ideas not built: `plan-project`, Keep it current | 430 | `shape-the-table-for-the-next-case` |
| Find the precedent | Looks for an earlier answer before asking | Where to look, and when a precedent applies | Making a repeated decision a default: `review-plugin`, Work the feedback | 150 | untested |
| Record it in one line | Nothing shown: plain Claude wrote its call into the plan too | The *(by precedent)* mark and its source | The full form of a decision: `plan-project`, Lay it out | 130 | `write-the-call-into-the-plan`, `which-phone-number-wins` |
| Escalate only these | Asks about six kinds of call only; still asks where it should decide | The closed list of what the user decides | The list of outward actions: `plan-project`, Plan with no user present. Data classes: `secure-project`, Classify the data | 230 | untested |
| Report the rest as a count | Gives settled calls as one number, not a list | The count line | What else the batch lists: `plan-project`, Go from conversation to plan | 40 | untested |

## To settle when this skill is next edited

- Overriding a skill (MD56, PP139, WS73): propose it while planning, since approval signs it; afterwards, ask.
- The batch (MD61, PP148): `plan-project` step 9 lists proposals too; approval signs only what it shows.
- Unattended security questions (MD60, PP160): the owner's to settle.
- Small calls without precedent (MD49, RV83): decide them; the scores show too much asking.
- Precedents that disagree (MD57, BP78): ask only where the design turns on it, so the build goes on.
- Unattended skill reports (RP32): `review-plugin` never decides them; a skill edit reaches every project.
- Promoting decisions only proposed (RP36, MD46): still only a hint, since nobody agreed.
- Marks in autonomous mode (RV87): keep *(by precedent)*, so the user reads only invented calls.
- Changes to the Brief, missing from the description (MD1): add them; the body has them.
- Costly requirement, purpose unclear (PP140): add it here; this list claims to be complete.
- One copy per rule; a pointer, not a copy (WS63, RP129): The principles, the widest statement.
- One name per concept: `plan-project`, Write it for Claude; the plan holds the Terms.
- Outward actions (MD53): `plan-project`, Plan with no user present, which lists them.
- Confirming a rewrite or a deletion (MD52): `use-git`, Push, and `retire-project`, Ask before each step; an unattended escalation here goes ahead.
- Ask-first opening: `write-skills`, Open consistently, which sets its shape.
