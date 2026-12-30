# Lay out a plan

The form of every line under the headings `SKILL.md`'s Lay it out lists, how those lines are worded, the skill each section is drafted from, how to read them for each kind of project, and how a plan is trimmed.

## The skeleton

````markdown
# <project>

<One sentence: what it does and for whom.>

Records: [`DEPENDENCIES.md`](DEPENDENCIES.md), [`costs.csv`](costs.csv), [`verification.csv`](verification.csv).

## Brief

### Goal

<The problem, who has it, and what done looks like as something observable.>

### Terms

- **<term>** — <its meaning; code uses this name for it>.

### Requirements

- **R1** <What it must do, in the user's words.>
  - Cost: <what it forces in the design, and what dropping it saves>.
- **R2** <A constraint: where it runs, offline, reproducible, private, fast.>
  - Cost: <…>.

### Not yet

- **<left out deliberately>** — <what would earn it>.

## Design

### Inputs

- **<source>** — <what it is, where from, format, size and frequency, credentials, how far it can be trusted; its class (`secure-project`)>.

### Data flow

1. **<stage>** — one row is <…>, keyed by <…>; <its layer, how it loads and how fresh it must be (`design-pipeline`)>; <the transform to the next stage>. (IO)

### Outputs

**<artefact>** — <where it goes, format, write rule (overwrite or append-only), who reads it; its class>.

| column | type | meaning |
|---|---|---|
| <name> | <type> | <meaning; mark the key> |

### Interface

```bash
<a real invocation>
```

<Sample output, what goes to standard output and what to standard error, exit codes, and the schedule if it runs unattended.>

| method | path | returns |
|---|---|---|
| <GET> | <path, with its query bounds> | <shape; link the Outputs table> |

- **<screen>** — <the question it answers, what it shows from which output, how it refreshes, and its design (`design-interface`, Plan the design before the code)>.

### Runs on

- **<artefact>** — <host and tier, its limit that matters and the expected use of it, the expected monthly running cost ($0 inside the tier), how it is deployed from the repo; the date the tier was checked>.
- **Way back** — <for each deployed artefact, how it returns to its last good version and the milestone that tries it once; for each store whose data cannot be fetched again, its backup, how long one is kept and the milestone that runs a restore from it>.
- **Upkeep** — <for anything that keeps running: who is told when a run fails and how a fix reaches them, how often dependencies are updated, and the dates to act on, such as a credential's rotation or a tier's limit> (`review-project`, Keep a live project running).
- **Teardown** — <what is kept when the project is retired: the plan, the records, which data is archived and where; anything left standing> (`retire-project`).
- **Threat model** — <for a project holding a credential or data that is not public: each secret and class, each input that may carry instructions, each outside call and served surface, what could reach or leak each, and the control that stops it> (`secure-project`).
- **Unattended runs** — <whether the build or the job runs with nobody present, where (a cloud session on this repository alone, or a local run for low-risk public work), what it is given beyond the code (a network level, a secret: none by default) and what it is withheld, or "none: every run is attended"> (`build-project`'s `references/unattended.md`).

### Errors

- **<what goes wrong>** — <fail, skip or empty, and the message>.

### Decisions

- **D1 <choice>** over <alternatives> — <why>; <cost>; <source: the doc, tool or measurement that settled it>; <overrides `<skill>`, <section>, where it does>; (proposed) until the user signs it off.

## Delivery

### Verification

- **R1, R5** — <the check that would catch their failure, by name: a test, or a real run with an expected count>; <the bad version it was shown to fail on>; <its cost, where it is not free>.
- **R2** — <a timed run on full-size input, within its budget>.
- **R3** — <for an endpoint, a request and its expected body; for a screen, the output it renders and a check that it renders it>.
- **R4** — <for a figure worked out by a rule, the source outside the project it is held against, such as the publisher's worked example or table, and the case compared; the build adds how it came out>.
- **Way back** — <the last good version put back after a deploy, and a restore run from a backup, each with what shows that it worked>.
- **Acceptance** — <what no single line shows: the project installed from a fresh clone as the README says, the suite at `write-tests`' coverage levels, and the real path run end to end on the finished project>.
- **Not checked** — <each failure the chosen checks leave uncaught, and why that is accepted>.
- **Challenge** — <the date, what `plan-checker` found and the IDs that answer it; or why it was skipped>.

### Milestones

- [ ] **M1 <name>** — R1, R2; done when <check>.

## Open

### Assumptions

- **A1** <what was assumed in place of an answer> — <why it is the likely answer, and its source>; <what changes if it is wrong>.

### Questions

- **Q1** <question> — recommended: <answer>; blocks M2.

### Ideas

- **I1** <a better way noticed but not asked for> — <the case for it, and what it would cost>; not built.
````

## Write it for Claude

- **Cite by ID.** A milestone, check or plan-mode step that names R4 shows what it serves, and a requirement nothing cites is visibly unbuilt.
- **Keep one series per letter for the whole plan**: R, D, M, A, Q and I are the only letters, and requirements for one component are grouped under a label, never a new letter, since every record cites them by these.
- **Use the Terms everywhere**, in the plan and in the code: a second name reads as a second thing.
- **Write what is decided as fact** — "Each day is written to its own file" — mark what Claude decided alone *(proposed)*, or *(by precedent)* where `make-decisions` settled it, and put what only the user can settle under Open; a "could" in the Design gets built as either.
- **Write each decision as one entry, its rejected alternative and source included**: without the alternative it gets reopened, or quietly reversed by a build that means well; without the source nobody can check it.
- **Keep only what changes the build.** A line no milestone or check would read differently without belongs in the README.

## Draft each section from its owner

- **Inputs and Outputs** — each one's class, and where it may go: `secure-project`.
- **Data flow** — the layers and boundary: `structure-python`; the style: `be-functional` and, for frames, `use-polars`; each table's grain, layer, load, freshness and contract: `design-pipeline`, before the store is picked from `store-data`; a query other projects read it by: `write-sql`.
- **Interface** — the entry point: `write-entry-points`; its look, wording and bar: `design-interface`; any message to the user: `send-messages`.
- **Runs on** — `deploy-project` and `run-unattended`.

## Order the first milestones

- **M1 of a Python project** is the scaffold from `setup-python`, logging, and the first real path from input to output, however thin.
- **M2 of a job that runs unattended** makes it run and fail visibly with nobody watching — the schedule, the lock, the exit codes and `status` — before any screen: a screen is earned by data worth showing, and a pipeline that stops silently leaves none.
A notification is part of M2 only when a requirement asks for one; `run-unattended`'s Report the outcome says what signals a failure until then.

## Read the Design by what the project ships

The skeleton is written for a program that turns inputs into outputs; any other kind of project keeps every heading and reads each by what it ships:

- **A library** — Interface is its public API, and Data flow traces its main call paths.
- **A content or configuration repo** (docs, skills, dotfiles) — Inputs are what it is written from, Data flow is how a change travels from source to where it takes effect, Outputs are the files it ships and their format, and Interface is how a person or tool invokes them.

## Fill in the parts

- **The schema table is for a tabular output only**, its rows in the order the columns are stored (`store-data`, Shape a stored table).
- **The endpoint table is for an HTTP API only**, and the screen list for a dashboard or GUI.
- **Runs on names a host for every artefact that runs when the user is not at the shell**, a launchd or systemd unit on the user's own machine included, from `deploy-project`'s and `run-unattended`'s picks.
- **The Way back line covers two things**: each deployed artefact names how it returns to its last good version, and the milestone that tries it once; each store whose data cannot be fetched again (private records, hand-entered data, history the source no longer serves) names its backup, how long one is kept, and the milestone that runs a restore from it into a scratch copy.
A project that deploys nothing skips the first, and one whose data can all be fetched again the second; the plan names the host's own way of each, from its docs.
- **A Verification line may cover several requirements, and every requirement appears on one** (`SKILL.md`, Choose the checks).
- **A `Next` list under Milestones holds what comes next**, where work continues past the milestones: five to ten lines, in order, for a fresh session.
- **The Acceptance line runs last**, beside every other line, in `build-project`'s Finish the build.
- **Where work arrives continuously**, as issues or feedback, the milestones cover only the planned work, and Verification names where the rest is tracked.

## Trim a plan

- **Trim at sign-off.** Drop the *(proposed)* marks it covers, and history that changes nothing anyone does (dated quotes, "was:" trails, how a decision got there), since git keeps it.
- **Cut text, never records**: each decision becomes one line (the choice, the alternative it beat, its cost and a pointer to the evidence), test logs and long reasoning move to the pull request or skill they belong to, a figure stated in several decisions moves to one table, and finished milestones collapse to a line.
- **In any trim every ID and each decision's substance stay**; a cut that would change one is raised like any other change.
- **In a plan rewritten whole around a restated aim**, keep every requirement's and decision's number, mark a dropped one superseded, naming what replaced it, and never reuse its number, since commits, issues and `verification.csv` cite them; collapse finished milestones to one line with their range and closing date; and state once, at the top, which carried-over items are signed off and which are proposed, not on each line.
