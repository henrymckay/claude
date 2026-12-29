# Map of use-git

Keeps history clean and reviewable; loads before the first git command that writes, in any repository. Limit: 850 words.

| Section | Adds | Holds | Does not hold, and where that goes | Limit | Tests |
|---|---|---|---|---|---|
| Description | Loads before a commit, branch, push, tag or pull request | Triggers | Rules: the body | 80 | `trigger-use-git` |
| Use git | Nothing shown | Neighbouring skills, common mistakes | Ask-first shape: `write-skills`, Open consistently | 125 | untested |
| Branches | Works on a branch unless the plan records otherwise | Where work is committed, and how it is merged | When a milestone merges: `build-project`, Work without waiting. Unwatched runs: `plan-project`, Plan with no user present | 110 | untested |
| Commit | Stages by path and adds no credit line; plain Claude failed three in three, partly through sandbox faults | Identity, staging, messages, footers | Finding and removing a secret: `secure-project`, Keep secrets out. Wiring the hook: `setup-python` | 365 | `commit-only-your-own-work` |
| Push | Pushes finished work unasked; asks before rewriting history | When to push; which git commands need a yes | Deleting a repository: `retire-project`, Ask before each step. Settings that block a push: `secure-project`, Use Claude Code's own controls | 80 | untested |
| Release | Tags at a milestone, not at every merge | Version numbers and tags | Bumping a Python version: `setup-python` | 50 | untested |

## To settle when this skill is next edited

- Force-push and history rewrite, allowed here on sign-off but denied by the settings template (UG30, SP166, SP169): the owner's to settle.
- Confirming a rewrite (UG30, SP137, MD52): Push owns it, since this skill is loaded whenever git writes; the others point here.
- Ask-first opening (UG7): `write-skills`, Open consistently, which sets its shape.
