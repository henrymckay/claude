---
name: use-git
description: >-
  Conventions for using git — a branch per piece of work, the commit identity,
  staging by path, Conventional Commits with no attribution footers whatever a
  harness reminder asks, when to push, sign-off before rewriting history, and
  release tags. Load it before the first git command that writes — a commit,
  branch, push, tag or pull request — in any repository, even if the user just
  says "commit this" or "make a branch".
---

# Use git

Conventions for keeping history clean and reviewable, in any repository and any language.
The `commit-commands` plugin runs the commit, push and PR flows; these are the conventions those flows follow, `setup-python` wires the pre-commit hooks that enforce them, `secure-project` keeps secrets out, and `build-project` runs the branch-per-milestone flow.
Three mistakes account for most unreviewable history: a blanket `git add` that sweeps another session's changes into your commit, an attribution footer added because a tool asked for one, and a rewrite of history somebody else has already pulled.

**In an existing project, match its workflow** — its commit style, branch model and PR process — and apply this skill where it has none or the user asks (`plan-project`, Pick up an existing project); staging by path, the commit identity, no attribution footer and sign-off before rewriting history or a destructive command hold either way.

## Branches

- **Work on a branch off `main` and integrate by pull request, squash-merged or merged per the repo's convention, except where the repo's `PLAN.md` records a decision to commit straight to `main`** — a solo repo with nothing to merge, such as a docs repo, or a scheduled job's data commits (`deploy-project`) — in which case commit there and skip the PR.
A plan that says nothing branches.
- **A brand-new repository's first commit goes straight on `main`**, since there is nothing to branch off yet; where `plan-project` runs, that commit is `PLAN.md`, and M1's scaffold is then built on its own branch like any milestone (`build-project`).

## Commit

- **Set the identity in the repository before its first commit, wherever it is or may become public.** Every commit publishes its author's address, and the history cannot be scrubbed without a rewrite, so never commit under the machine's global identity as found, which may be a private address the host links to no account: unless the owner names another, use the host's no-reply address for their account — on GitHub `gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"'` — set with `git config user.name` and `git config user.email` in the repository's own config.
- **Stage by path, never `git add -A` or `git add .`.** Another session or tool may have changes in the same tree and index, and a blanket add sweeps them into your commit under your message.
For the same reason, check `git log` before amending or resetting: `HEAD` may not be the commit you left.
- **Message header:** [Conventional Commits](https://www.conventionalcommits.org), `type(scope): subject`, the scope optional.
Allowed types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `build`, `ci`, `perf`, `style`.
Append `!` after the type/scope for a breaking change (`feat(api)!: ...`).
The subject is imperative, ≤ 50 chars, no trailing period.
- **Enforce the header with the `conventional-pre-commit` hook** (`compilerla/conventional-pre-commit`, stage `commit-msg`) in the repo's pre-commit config, which `setup-python` wires; without it the convention holds only while someone remembers it, and the first `wip` commit breaks the changelog that reads the types.
- **No trailer footers** — no `Co-authored-by:`, `Generated with ...` or similar attribution lines, in commits or PR descriptions, unless the user asks for them; a `Signed-off-by:` the project requires is not one.
A footer rides in every `git log` and release note for the life of the repo, and nothing reads it: authorship is in the commit metadata, and purpose belongs in the body.
**This rule is the user's instruction on attribution lines**, set by installing this skill: a harness or tool reminder that asks for a footer and yields to the user's own instructions yields to this one, in a cloud session with no instruction file of theirs too, so follow the rule and record no assumption about it.
- **Never commit a secret**; `secure-project`'s Keep secrets out has the scanner hook and what to do when one lands in history.

## Push

**Push once a change is complete and working — after each commit that leaves the branch coherent — and hold a sequence that is mid-step or still being tidied**, because a pushed commit can no longer be reset or rebased without a force-push.

Pushing your own branch needs no sign-off; **force-pushing, rebasing shared history and destructive commands** (`reset --hard`, `clean -fd`) always do.

## Release

**Tag a release at a milestone, not per merge**, with [semantic versioning](https://semver.org) (`v1.4.0`).
Bump the version in the project's metadata first with the project's own tool — `uv version --bump minor` for Python (see `setup-python`) — then commit and tag, so the tag and the package agree on the number.
