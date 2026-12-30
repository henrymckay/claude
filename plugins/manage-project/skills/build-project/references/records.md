# Keep the records

What each of the three records holds, for `SKILL.md`'s Keep the records, which says when each is written.
`costs.csv` has its columns and its script in `choose-model`, Record what a stage cost.

## Write `DEPENDENCIES.md`

```markdown
# Dependencies

The plan is [`PLAN.md`](PLAN.md).

## Accounts and services

- **<provider> <service>** — <the tier relied on and the limit that matters>; used by <artefact>; opened <date>; holds <every repository, database, bucket, topic, schedule or token created there>; running cost <the month's bill, $0 inside the tier> at <the usage read against that limit> on <date read>, cap <the spend limit, or none>; removed by <command or console step>.

## Credentials

- **`<NAME>`** — grants <scope> on <account>; kept in <store>; read by <consumer>; created <date>, rotate by <date>; revoked at <where>.

## Tools

- **<tool> <version>** — needed by <the build, the run or a hook>; installed with <command>.

## Connectors, plugins and skills

- **<name>@<marketplace> <version or commit>** — <a plugin, skill, language server or connector>; from <its source repository>; runs <its hooks and servers, or nothing>; relied on by <the plan, the build or the run> for <what>; installed by the user at <scope> on <date>, or proposed and not installed.

## Packages

The lock file lists them.
```

- **A step the owner takes by hand for the project is an entry too** — a token, a secret, an install, an account or repository setting — named where the skill asks for the step, with who took it and how it is undone, since `retire-project` reads the teardown from this file and a step nobody recorded outlives the project.
- **Write how each thing is removed when it is created**, since that is when the command is known.
- **The code host's own account counts**, since the project dies with it.
- **Every plugin or skill outside the house family that the work relied on gets a line**, with the version `claude plugin list` shows, since a session on another machine has only this file to say what the build had loaded; the house plugins share one line with their release tag.
- **Runs on says what the design chose; this file says what exists.** Where they disagree one is wrong, and `review-project` checks one against the other.
- **What the deployed project costs to run goes on its account's line, never in `costs.csv`**, since it is a bill per service, not per stage.
- **Read each account's running cost from the provider once the artefact has run for a day**, from its usage or billing page or command, never estimated from the plan, and again at every review, so a service nearing the edge of its tier shows before it bills or stops.

## Append to `verification.csv`

One row for each Verification line a gate, a review or the acceptance run checks, pass or not.
Never edit a row: a line's last row is what the project now shows, and the earlier ones say when that changed.

- **`command`** — what was run.
- **`commit`** — the short hash it ran on.
- **`date`**
- **`line`** — the line's ID, `Acceptance`, or `coverage`.
- **`printed`** — the counts it printed, on one line; for a derived figure, the outside source and its value beside the project's, or the value from memory and where to confirm it, or `not independently checked`.
- **`result`** — `pass`, `fail` or `not run`.
- **`stage`** — the milestone, `review` or `acceptance`.

## Add the records to an older project

A project built before these records existed gets them at its first review, in three different ways, since only one can be rebuilt honestly:

- **Reconstruct `DEPENDENCIES.md`** from the workflows, the host's secret listings, the plan's Runs on and each provider's console, and say so in its opening line (`Reconstructed <date> by review; entries before then were not recorded as they happened`).
- **Start `verification.csv` at the review and the acceptance run**, never back-filled from milestone notes, whose checks no longer exist to re-run; the plan's notes stay where they are as the earlier evidence.
- **Start `costs.csv` with its header and the review's own row**, and name in the report the stages whose transcripts are gone or were never totalled, rather than a row of guesses.
