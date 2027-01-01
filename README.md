# 🤖 claude

[Claude Code](https://code.claude.com/docs) plugins that let Claude plan, design, build, review and run a project from a short prompt.
They settle in advance the decisions that recur across projects, so Claude neither asks nor re-decides them.
When a skill steers Claude wrong, the gap is filed and a sweep fixes it.

[`PLAN.md`](PLAN.md) holds the aim, the decisions and what is left out on purpose.

## 📦 Plugins

Each plugin installs on its own and names any skill it needs from a plugin you left out.
`manage-project` and `develop-plugin` install from [`claude-marketplace`](https://github.com/henrymckay/claude-marketplace) since 2027-01-01; this repository lists the other four.
Both lists are named `henrymckay`, so a machine adds one or the other.

- **`manage-project`** — a project's life, code or not, from a loose conversation to checked work, in [its own repository](https://github.com/henrymckay/claude-manage-project).
  - [`plan-project`](https://github.com/henrymckay/claude-manage-project/tree/main/plugins/manage-project/skills/plan-project) sizes a job and distils one `PLAN.md`, with one batch of questions and a fresh agent's challenge.
  - [`build-project`](https://github.com/henrymckay/claude-manage-project/tree/main/plugins/manage-project/skills/build-project) builds it milestone by milestone, each proved before its tick.
  - [`review-project`](https://github.com/henrymckay/claude-manage-project/tree/main/plugins/manage-project/skills/review-project) proves it does what was asked, with a fresh agent's review and its fixes.
  - [`maintain-project`](https://github.com/henrymckay/claude-manage-project/tree/main/plugins/manage-project/skills/maintain-project) looks after what is live and takes it down, confirming each removal.
  - [`choose-model`](https://github.com/henrymckay/claude-manage-project/tree/main/plugins/manage-project/skills/choose-model) decides who does the work, on which model, within a cost limit.
  - [`secure-project`](https://github.com/henrymckay/claude-manage-project/tree/main/plugins/manage-project/skills/secure-project) keeps private data and credentials where their class allows, and says how to set Claude Code's own permission controls and sandbox.
  - [`use-git`](https://github.com/henrymckay/claude-manage-project/tree/main/plugins/manage-project/skills/use-git) sets branching and [Conventional Commits](https://www.conventionalcommits.org).
  - [`work-alone`](https://github.com/henrymckay/claude-manage-project/tree/main/plugins/manage-project/skills/work-alone) goes on without you, leaving you what is yours to decide.
  - [`write-markdown`](https://github.com/henrymckay/claude-manage-project/tree/main/plugins/manage-project/skills/write-markdown) writes for the person or model that will read it.
  - Four agents work apart from the session: `plan-checker` challenges a plan, `builder` builds one milestone, `evaluator` uses a page as its reader would and `reviewer` reads finished work.
- **`design-project`** — what a project shows and holds, settled before it is built.
  - [`design-interface`](plugins/design-project/skills/design-interface) sets one house look and a bar for every surface: screen, alert, command line, API, README.
  - [`design-pipeline`](plugins/design-project/skills/design-pipeline) shapes each table's grain, loads and freshness, daily or intraday.
- **`write-code`** — how the code itself is written, whatever the toolchain.
  - [`be-functional`](plugins/write-code/skills/be-functional) is the default style.
  - [`be-oop`](plugins/write-code/skills/be-oop) is object-oriented design where it fits.
  - [`write-python`](plugins/write-code/skills/write-python) covers typing, naming and the error model.
  - [`write-typescript`](plugins/write-code/skills/write-typescript) does the same for TypeScript, React and Cloudflare Workers.
  - [`write-sql`](plugins/write-code/skills/write-sql) decides where SQL belongs, with a [DuckDB](https://duckdb.org) reference.
  - [`write-tests`](plugins/write-code/skills/write-tests) covers tests in any language, with `pytest` for Python and Vitest for TypeScript.
  - [`use-polars`](plugins/write-code/skills/use-polars) covers idiomatic [`polars`](https://pola.rs).
- **`structure-app`** — a Python application's set-up and shape.
  - [`setup-python`](plugins/structure-app/skills/setup-python) scaffolds with [`uv`](https://docs.astral.sh/uv), `ruff`, `pyright` and `pytest`.
  - [`structure-python`](plugins/structure-app/skills/structure-python) lays out a pure core behind ports and adapters.
  - [`write-entry-points`](plugins/structure-app/skills/write-entry-points) builds the CLI, API, dashboard or scheduled job, with the toolchain for a TypeScript front end or Worker.
- **`run-project`** — a project in the real world.
  - [`store-data`](plugins/run-project/skills/store-data) decides where data lives: Parquet, DuckDB, MotherDuck or SQLite.
  - [`run-unattended`](plugins/run-project/skills/run-unattended) runs a job nobody watches.
  - [`deploy-project`](plugins/run-project/skills/deploy-project) picks a free or near-free host for each artefact.
  - [`send-messages`](plugins/run-project/skills/send-messages) decides how a job reaches you.
- **`develop-plugin`** — making plugins like these and keeping them healthy, from [its own repository](https://github.com/henrymckay/claude-develop-plugin).
  - [`write-plugin`](https://github.com/henrymckay/claude-develop-plugin/tree/main/plugins/develop-plugin/skills/write-plugin) makes or changes a plugin, a skill or whatever serves better, losing no rule.
  - [`review-plugin`](https://github.com/henrymckay/claude-develop-plugin/tree/main/plugins/develop-plugin/skills/review-plugin) finds what is wrong with a whole plugin, works through several faults and undoes a bad update.
  - [`report-fault`](https://github.com/henrymckay/claude-develop-plugin/tree/main/plugins/develop-plugin/skills/report-fault) records a fault met in the middle of other work, and goes back to it.
  - One agent, `fresh-reader`, checks work it had no part in.

## 🛠️ Install

Install any subset, pinned to the newest release tag.

```bash
claude plugin marketplace add "henrymckay/claude#$(git ls-remote --tags --refs --sort=-version:refname https://github.com/henrymckay/claude.git 'v*' | head -n 1 | cut -d/ -f3)"
claude plugin install write-code@henrymckay
```

Where plugins cannot be installed, symlink them instead.

```bash
git clone https://github.com/henrymckay/claude.git
git clone https://github.com/henrymckay/claude-manage-project.git
mkdir -p ~/.claude/skills
ln -s "$PWD"/claude/skills/* "$PWD"/claude-manage-project/plugins/manage-project/skills/* ~/.claude/skills/
ln -s "$PWD/claude/instructions/symlinked.md" ~/.claude/CLAUDE.md
```

> [!WARNING]
> Never link the skills on a machine with the plugins installed.
> Both together load every skill twice.

Symlinks leave out `develop-plugin`, which its own repository holds.
Link again after a skill is added.

## 🎛️ Configure

- **Feedback** — `/plugin configure develop-plugin@henrymckay` sets `feedback` to `issues` (the default), `file` or `off`.
  Use `file` on a machine whose work must not reach a public tracker.
  `off` records nothing, though a small model still checks each reply.
- **`CLAUDE.md`** — only your own rules with the plugins installed, since each plugin prints its skill list into sessions and working subagents, like the owner's [`installed.md`](instructions/installed.md); with symlinks, [`symlinked.md`](instructions/symlinked.md) adds the start-up text and the feedback rule.

## 🧩 Companions

From Anthropic's [official marketplace](https://github.com/anthropics/claude-plugins-official); each skill using one works without it.

- **`skill-creator`** drafts and tests a skill and tunes its description, for `write-plugin`.
- **`plugin-dev`** builds and checks a plugin's other parts, for `write-plugin`.
- **`commit-commands`** runs the commit and pull request flows `use-git` sets conventions for.
- **`pyright-lsp`**, **`typescript-lsp`** and **`claude-security`** for type errors and security.

`plan-project` also looks for an outside plugin where no skill here covers a language or domain, and proposes it.

## 🔁 Feedback and sweeps

1. **Feedback** — when a skill steers Claude wrong, Claude files an issue labelled `skill-feedback` on the plugin's repository, or keeps it in `~/.claude/plugin-faults/` and offers it in its reply where you cannot push.
   A `Stop` hook sends Claude back if it forgot.
2. **Sweep** — `review-plugin` works through the open issues and runs every drift check, on schedule or when asked.
   Where it reworked a plugin, one you start also ends with a read-only review on the strongest model.
3. **Pull request** — each sweep lands as one pull request whose body is its report.

Each plugin's `evals/` holds a casual prompt that should fire each skill, and, where a neighbour could claim one, a prompt that should not.
Pass `--trust-plugin` only for a plugin whose source you have read.
Add `--scaffold --allow-tools Write` where a case starts from a prepared folder.

```bash
cd plugins/write-code
claude plugin eval . --ablation none --no-publish --trust-plugin
```

## 🧪 Trial builds

The trigger suites show a skill loads; a trial build shows it steers well.
A trial is meant to run as a Claude Code cloud session given only the trial's repository, with the house plugins loaded by a pinned start-up hook ([`work-alone`'s set-up](https://github.com/henrymckay/claude-manage-project/blob/main/plugins/manage-project/skills/work-alone/references/cloud.md)).
The control build of 2026-11-22 ran three that way, one prompt with all, none and two of the plugins.
Its work is to come back as a branch, and your reading of the diff decides whether it is finished; a sweep then works through the build's feedback.
[`PLAN.md`](PLAN.md)'s `Next` list orders them.

## 📄 Licence

[MIT](LICENSE).
