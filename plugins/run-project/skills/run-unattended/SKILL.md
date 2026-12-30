---
name: run-unattended
description: >-
  The operational side of a job that runs on a schedule with nobody watching,
  on any host — which day it fetches, the overlap lock, catch-up and backfill,
  exit codes, failed items, a status command, logs, a launchd or systemd unit
  on the user's machine. Load it before the first line of a scheduled job or
  its schedule, or of a service kept running — even if the user just says "run
  this every night", "cron this" or "why did last night not run". Not for
  picking a cloud host: deploy-project's.
---

# Run unattended

How a job behaves when a scheduler, not a person, starts it.
The driver itself is the Jobs section of `write-entry-points`' Python reference; the manifest it writes and the data directory it locks are `store-data`'s; this skill covers what happens between the two when nobody is watching.
`send-messages` builds the alert once one is earned, and the Actions workflows live in `deploy-project`'s `references/github-actions.md`; how fresh each table must be, and so how often the job runs, is the plan's, from `design-pipeline`.
Three mistakes account for most quiet failures: a slow night overlapping the next so two runs write one partition; a job that repairs missed nights without limit or without a trace, so a month offline becomes a bulk fetch on someone else's rate limit and nobody learns the machine was off; and a unit file that works in the shell and fails under the scheduler, whose environment has no `PATH` worth the name and no `.env`.

**In an existing project, keep its scheduler and run conventions** when adding to it, and apply this skill when starting, rewriting or restyling one, or when the user asks.

## Name the day

**The nightly command fetches yesterday in UTC**, then any day its catch-up window finds missing (Make a run rerunnable); a `--day` option overrides it for a re-run, and a source that revises a day after publishing earns a `--days-back` that re-fetches the revised days too, recorded under Decisions with the source's revision window.
Compute it from the UTC clock, not the local one, and schedule the run after midnight **UTC**: at 00:30 local time in a zone an hour ahead of UTC it is still yesterday in UTC, so "yesterday" comes out as the day before and a day is skipped while that offset holds.

```python
def yesterday(now: datetime.datetime) -> datetime.date:
    """Return the last complete UTC day, whichever zone the clock is in."""
    return now.astimezone(datetime.UTC).date() - datetime.timedelta(days=1)
```

Size the hour from when the source publishes, not from midnight: a feed that posts yesterday's figures at 06:00 is empty at 02:00, and an empty answer stores as a quiet day (see `structure-python`, Write an adapter).
**A source that publishes late in its own time zone or on a business calendar** names its last complete day from its own calendar and release time, and its `--days-back` window is sized to its publication lag plus its revision period.
**A job that runs more often than daily names its period the same way**, the last complete period in UTC, and also stores the one still forming only where the plan says how an open record is kept (`design-pipeline`, Keep open and final records apart).
A run outside the source's hours that finds nothing new writes no partition, records its manifest row with no rows and exits 0, and staleness counts only the hours the source publishes in, so a closed market or a weekend raises nothing.

## Make a run rerunnable

- **Lock the data directory with `fcntl.flock` on `<data_dir>/.lock`**, taken non-blocking at the top of every command that writes — `nightly`, `fetch`, `compute`, a backfill — and held to the end, from one `held()` in `adapt/lock.py` (see `structure-python`).
The kernel releases it when the process dies, where a PID file outlives a crash and blocks every later run until someone deletes it; `fcntl` is Unix-only, which the house targets are.
On an ephemeral runner writing to a hosted store there is no lasting directory to lock, so the scheduler's own guard is the lock, such as an Actions `concurrency` group (`deploy-project`'s workflow reference).
- **When the lock is held, log one line, write no manifest row, print nothing on standard output and exit 0.** The run in progress is the one that counts and writes the night's row; a row from the run that lost would be a second record of one night, and a non-zero exit would make the scheduler record a failure and a restart policy fire a third copy.

```python
@contextlib.contextmanager
def held(path: pathlib.Path) -> collections.abc.Iterator[None]:
    """Hold the overlap lock for the block, or raise if another run has it."""
    with path.open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
```

The second holder gets `BlockingIOError`; catch it in the driver, where the exit code is decided.

- **Catch up within a bounded window, and no further.** After yesterday, the nightly fetches each day of the source's `catch_up_days` before it (default 3, beside `tolerance` in its YAML; `structure-python`, Configuration) that has no `stored` row in the manifest, through the same call as `--days-back`, so a night the machine slept or the scheduler skipped fills itself the next night.
Each filled day's manifest row starts after its day, so `status` lists it as late and the outage stays on record; yesterday goes first, so a catch-up that meets the day's request budget (`structure-python`, Write an adapter) costs only late days, which the next night retries.
- **Leave a gap wider than the window for an explicit backfill**: the nightly fetches only the window and logs the days it left, `status` reports them, and `fetch --from --to` fills them when someone asks, so a month offline never becomes a bulk fetch on someone else's rate limit that nobody chose.
- **Fetch a source whole each night where it re-serves its full history in one request** at the cost of one day's, replacing each item's history: it absorbs revisions the source makes to the past, and the catch-up window and backfill apply only to sources fetched by day.
- **Make backfill the same code path as the nightly**, so a day fetched late lands in the same partition as a day fetched on time: called once per day where the source answers one day per request, and once per range where its endpoint serves an item's whole range in one.
A per-day loop over a ranged endpoint multiplies the requests by the days asked for, so there the fetch port takes a first and a last day (`structure-python`, Code), the store splits the answer into day partitions, the manifest row carries both days (`store-data`), and the nightly, `--days-back` and a backfill are one call with different bounds.

## Report the outcome

- **Exit `0` when every source stored, `1` when any is `partial` or `failed`, `2` for a usage or configuration error** — a bad option, a missing token, an unreadable `.env` — joining the `2` `typer` already returns for a bad invocation.
A scheduler and a shell both branch on non-zero; the split between 1 and 2 tells a reader of the log whether to look at the source or at the machine.
These codes hold for every command, interactive or scheduled; the one run that stores nothing and still exits 0 is the one that found the lock held (above).
- **A source absorbs as many failed items a night as its YAML's `tolerance`** (default 0; `structure-python`, Configuration): at or below it the source is `stored` with the count in the manifest's `failed_items`, above it `partial`.
An item that dies for good would otherwise turn every night red until someone edits `items.csv`; the tolerance says how many such losses are routine, and the manifest still counts each.
Rows rejected by validation alone leave a source `stored`, since the quarantine already counts them.
- **A partial fetch stores what arrived**, lists the failed sources and items on standard error and exits 1.
Discarding the good sources because one failed turns one outage into a full missed night.
- **`status` reads the manifest and exits 1 when any source is stale or has a gap the catch-up left**, printing which and since when, and lists the days filled late; it is the health check, so anything that can run a command can watch the job.
Define stale per source from the freshness the plan states for it (`design-pipeline`, State the freshness), else from how often it publishes, with a default of two missed periods while only a person reads `status`.
- **Once a scheduled `status --alert` watches the job, set stale to one period plus a margin, and fire the watch later than the job's slot by more than that margin plus the scheduler's worst lateness**, so the watch after the first missed run reports it and a healthy late run is never called stale; this default rests on one project, so the next one tests it.
With two missed periods as the threshold, a nightly watched seven hours after its slot first alerts about 55 hours after its last good run, a night later than the plan promised; with 26 hours (a two-hour margin) on a scheduler that fires within the hour, it alerts at that first watch, 31 hours on.
On a scheduler that can run hours late, such as an Actions `schedule` (`deploy-project`, Run the pipeline), either trigger the job on time or widen the watch's offset past that lateness, since a margin smaller than the lateness alerts on a run that was merely late.
- **No notification until the plan requires one or the first outage goes unnoticed**, and say so in the README: until then the exit code, the manifest and a dashboard that shows its own staleness are the signals, and an alert costs a credential on the machine.
On Actions, GitHub's own mail for a failed run, which `nightly` and a scheduled `status` exit 1 into, is a signal with no credential and no code, but not an alert: it goes to whoever last edited the workflow's cron, only if their settings send Actions mail, on every failed run rather than a change of state, and never once the schedule is disabled; the plan names it under Decisions when it is relied on.
When an alert is earned, record it under Decisions, build it as `send-messages` says, and schedule `status --alert` as a second unit, timed as the stale rule above says: a night that never ran sends nothing of its own, so only a separate run can notice it.

## Log

- **Under a scheduler with a disk, the unit passes `--log-file <data_dir>/logs/nightly.log --log-level info` before `nightly`**, so the job keeps its own log, and before the command because they are the callback's options, which `typer` refuses after it with exit 2; the default level is for a person at a terminal, and under a scheduler the per-run INFO lines are the only record of what ran.
- **On Actions, the step passes `--log-level info` alone**: the runner's disk is gone when the job ends, so the log goes to standard error, which the run's own log keeps.
- **The rotation and the format are `write-entry-points`' Python reference, Logging**, which keeps colour codes out of a file or a capture.
- **The unit also captures standard output and standard error** to `<data_dir>/logs/<scheduler>.log` or the journal, for the summary row and anything that escapes before logging is configured — a traceback at import, a missing environment variable; launchd never rotates that file, so the job's own log stays the one to read.

## Schedule it

**Pick the scheduler by platform**, since each is already running there: a launchd agent in `~/Library/LaunchAgents` on macOS, a systemd user timer in `~/.config/systemd/user` on Linux, a `schedule` workflow on GitHub Actions when the job has no machine of its own.
`cron` runs everywhere but fires into a bare environment with no log capture and no missed-run handling, which is the work the other three do for you.
The launchd and systemd files are in `references/schedulers.md` and the Actions workflows in `deploy-project`'s `references/github-actions.md`; the unit lives in the repo under `deploy/` with its install line in the README, which also names the absolute paths to edit, since a unit carries the machine's home directory and a copy alone points at the wrong one.

- **Invoke through the project's environment**: `uv run --project /path/to/repo --frozen --no-dev myapp-cli nightly`, with `uv` by absolute path — the scheduler's `PATH` lacks the shell's additions.
`--frozen` runs what is locked instead of re-resolving against the network every night, and `--no-dev` matches the deploy's sync: a bare `uv run` syncs the default groups first, so it installs the dev group the deploy left out (uv 0.11).
- **Set environment variables in the unit; put secrets in a file the unit points at** — a `.env` the settings read by an absolute path (`write-entry-points`, Composition root), `EnvironmentFile=` on systemd, repository secrets on Actions — never in the unit, which is committed under `deploy/`; `secure-project` says where a credential that can act goes instead.
- **Set `WorkingDirectory` to the repo in every unit**, since a scheduler starts the job in `/` and a relative path the command is given would resolve there; the `.env` is found by its absolute path either way.
- **Know what each does with a missed run.** launchd runs a missed `StartCalendarInterval` on wake, merging several into one; systemd does so only with `Persistent=true`; Actions promises no start time, delays a run under load, by hours on a new repository, may drop it, and disables an idle public schedule (`deploy-project`, Run the pipeline).
The catch-up window fills what each misses, and `status` shows it.
- **Pick the scheduler by how late the plan lets a run start**, not by platform alone: a job whose freshness allows hours of lateness takes its platform's scheduler as above, while one that must start within minutes of its slot runs on a machine that is awake under launchd or systemd, or on Actions triggered from outside (`deploy-project`, Run the pipeline).

**Keep a service alive with a second unit**, `KeepAlive` or `Restart=on-failure`, one process per service; the dashboard reads the store, so a missed night shows there as staleness without the job and the dashboard sharing a process.

## Deploy

Clone the repository and `uv sync --frozen --no-dev`, with no Docker image on a machine you own (`setup-python`); the scheduler's `uv run --no-dev` then installs nothing.
On Actions the equivalent is `deploy-project`'s workflow, whose `uv sync --locked` fails the run when the lockfile is behind `pyproject.toml` instead of resolving silently.
