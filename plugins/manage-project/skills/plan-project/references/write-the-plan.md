# Write the plan

How `SKILL.md`'s Write the plan is done for a sizeable job: what a plan holds, the steps from a loose conversation to an approved plan, the requirements and the checks.

## Lay it out

**Read `skeleton.md` before drafting or filling in any section of a `PLAN.md`**: the headings, the form of each line, the skill behind each section, and how a library or content repo reads the headings.
Every plan has all its headings in its order, under **Brief**, **Design**, **Delivery** and **Open**, with "None" under one with nothing to say, so a settled blank reads differently from a forgotten one.

- **The Brief is the user's and the Design is Claude's answer**; Open holds what is still the user's to settle.
- **The plan is ticked off, never a log, and never copies what the three record files hold**: what was run, what it cost, what the build creates on each host, and every credential, tool and connector (`build-project`, Keep the records).
- **Runs on says the way back** for each deployed artefact and each store whose data cannot be fetched again, with the milestone that tries it, before the first bad deploy or lost disk asks for it.

## Go from conversation to plan

Draft the whole plan first and ask afterwards: a draft shows which gaps change the design, and lets the user react rather than invent.
Where one answer would change most of the plan, such as one device or several, send the batch before drafting what hangs on it.

- **Wrong** — "What storage do you want? Which scheduler?", one message per section.
- **Right** — a full draft with the house picks filled in, then one message: "A3 assumes Parquet; D2 picks launchd over cron because …; Q1 needs you — recommended: yes."

**Widen, then distil**: steps 2 and 3 open the problem up, and step 4 brings it down to the few things that matter.
**Plan in the session, on the model and effort `choose-model` gives a plan**; a prompt calling the project small or urgent shortens the plan, never the care it gets.
**Where a brainstorming or design skill has already run, its framing and choices start the draft**, cited as their source, and only the gaps go through the steps.

1. **Start in plan mode**, unless nobody is present; its approval is the plan's sign-off.
2. **Gather before asking.** Read the conversation, the repo, any neighbouring repo it reads from or feeds, and samples of the real input data.
   Where the input needs a credential, ask for it now and record a sample response, the first test fixture (`write-tests`).
3. **Frame it wider than the brief**, which names what the user thought of today; the design has to fit the domain and outlast the next request.
   Search the web and read the current docs of the libraries and comparable tools, not memory alone, and record each source beside the assumption or decision it informed; a claim you could not check is an assumption marked unverified, never a decision's source.
   - **Learn the subject as its practitioners know it**: their names for things, the standard data shapes and units, the method an expert would use, and what already exists to reuse rather than build (`make-decisions`, The principles).
     Take the Terms from it, over the user's word where they differ, recorded as an assumption.
   - **Say where you lack the expertise**: where the plan rests on a rule you cannot check — a country's law, a tax or medical rule, a trade's unwritten practice — say so in the plan and the reply, find the source its experts trust (the regulator, the standard, the vendor) and mark what rests on it unverified until read.
   - **Place the project**: who reads its outputs, which projects feed it or read from it, and what it plausibly grows into shape the names and seams (`make-decisions`, Decide from the general case); the growth itself goes under Not yet.
   - **Look past these skills**: where a language, framework or domain has none here, `research.md` says how to find, vet and propose an outside one; installing it is the user's step.
   - **Keep under Ideas**, with its case, a capability nobody asked for or a better shape for something the user fixed: listed, never built unasked, except where the request is for delight or discovery ("something I'd enjoy"), which asks for exploring first and a surprise or two.
4. **Distil the requirements** out of what the first three steps gathered (Distil the requirements, below).
5. **Draft every section from the skill that owns it** (listed in the skeleton, with the first milestones), pointing at that skill rather than restating it.
   **Aim for elegant and impressive.** Elegant is the simplest design that does the whole job, every part there for a reason: compare two or three for each structural choice, the losers recorded under Decisions.
   Impressive is what the user opens first being as good as the best of its kind: the Interface names that best for each surface (`design-interface`, Set the bar; the strongest tools found), and the milestones reach it unless the user lowers it.
   Verification holds the checks chosen as Choose the checks says, each one `write-tests` would accept.
   Size the work from the inputs' size and frequency: where speed or memory matters, the budget is a requirement with a timed check; where it plainly doesn't, a decision says so.
6. **Settle each gap from precedent, citing the nearest answered decision in one line, and leave as a question only what `make-decisions` escalates**, each with a recommended answer, so the user can reply "yes" or by number.
   What was assumed in place of an answer goes under Assumptions.
7. **Check the draft against itself**: every requirement cited by a milestone and a Verification line, every term used in one sense, every decision consistent with the Outputs, Interface and Runs on it touches, and every requirement checkable — a vague word such as fast, secure or robust gets a measure or a question, or the build picks one reading of two.
8. **Have the plan challenged before it is shown or built**, since a planner rereading its draft keeps its frame: start the `plan-checker` agent, on what `choose-model` gives a plan's challenge, saying first what it will cost.
   - **Answer every finding in the plan**, by a change or the reason it stands; what only the user can settle joins the batch, and with nobody present each answer is *(proposed)*.
     One round is enough, unless an answer replaces the frame or a structural choice.
   - **Record it on Verification's Challenge line.** An unapproved plan without that line is challenged whole, whoever drafted it; any other, only in what a later change touches.
   - **Scale it to the plan**: one that would cost more than the mistake it could catch is cut to the decision the `plan-checker` finds weakest, never one you name, and the Challenge line says so.
   - **Skip it only for an edit that leaves every requirement, decision and milestone as it was**, a tick included.
9. **Ask once, in one batch**: the questions with their recommendations, as multiple choice where the options are few; the proposed decisions, assumptions and ideas by ID, each decision with its alternatives, cost and source; those settled by precedent as one counted line (`make-decisions`); the checks chosen, their cost and what they leave unchecked, with the estimate for the work (`choose-model`, Say what it will cost); what the challenge changed or left open; and a line on what Claude would push back on in the brief.
   Each line stands alone, since approval signs only what the batch shows; ask again only where an answer opened a question the first couldn't have asked.
10. **Fold the answers in.** Each confirmed assumption or answered question moves into Requirements or Decisions; each overridden one changes the sections it touched.
11. **Call the plan complete when every question is answered** — an assumption the reply leaves alone counts as confirmed, and a question only the build can settle stays under Open — then present it in plan mode, and on approval write `PLAN.md` and commit it.
12. **Invoke `build-project` before the first line of code**; sessions that went from this skill straight to the code ran no review.

## Distil the requirements

A conversation leaves wishes, asides and repeats in the order they came to mind; finding the few separate things the work must achieve is your job, and everything after rests on it.

1. **Gather** every statement of intent, and what the goal needs that nobody said, marked as an assumption so the Brief stays the user's.
2. **Find the want behind each, and bring together those that share one.**
   Two requirements overlap where neither can be met or broken alone, so that whatever proves one proves the other; a detail goes under the requirement it refines.
3. **Keep the fewest that stand apart and together leave nothing out**, each one want, numbered, in the user's words where those carry it.
   A requirement says *what*; a *how* the user insisted on stays one, and one they only floated becomes a decision.
4. **Check it both ways**: every statement has landed in one requirement, and every requirement comes from a statement or a marked assumption.
   The batch says in a line what was merged or left out, so the user can put it back.

- **Wrong** — R3 "fast", R7 "shouldn't lag on my phone", R12 "loads quickly", R15 "use Redis?".
- **Right** — R3 "every screen answers within a second, on a phone too", which one timed check proves; Redis is weighed under Decisions.

Where two statements conflict, the later one wins, recorded as a question if it matters.
**Hold each requirement as stated unless you can propose something better, never something worse**: an alternative that gives up any part of what was asked (a live read turned into a nightly copy, a named store into a local one) is worse, however much simpler, even where a house pick favours it.
A conflict with a house pick is raised, never settled inside a proposed decision: a better alternative waits for the user, and with nobody present the requirement is built as stated and the alternative goes under Ideas.

## Choose the checks

Every requirement gets a check that would catch its failure, in the cheapest set that catches the failures that matter most: one rebuild spent about $248 on tests that passed while what the work was for had no test at all.

1. **Start from the requirements of the thing being changed**, not only of the project around it, and list for each how it would most likely fail and which failure would hurt most.
2. **Find the cheapest check that would catch each**, one check covering several requirements where it can: a command and its expected output before a test, a test before a real run, a real run before a judge.
   Each check names the requirements it covers; a requirement with no check and a check with no requirement are both findings.
3. **Show that each check fails on a deliberately bad version before its pass counts**: break the thing the way the failure would; a check that passes both ways proves nothing.
4. **Run the cheap ones first and stop once the answer is clear**; a dear check runs only on what the cheap ones passed.
5. **Show the user the set, its cost and what it leaves unchecked before any costly run** (step 9).
