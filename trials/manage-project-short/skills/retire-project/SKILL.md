---
name: retire-project
description: >-
  Takes down for good a project, or one service, scheduled job or store of it:
  what runs is stopped first, data archived before its store goes, credentials
  revoked and shown dead, each removal confirmed. Load before the first step
  that retires one or removes what it created — even for "tear it down", "shut
  it down", "I've stopped using this" or "delete everything it made".
---

# Retire the project

**It ends with nothing worth keeping lost, and nothing left that still runs, bills or can sign in.**
Load `keep-safe` too, which says what a person confirms.
Follow the project's own teardown notes where it has them; the rules in bold hold either way.

## Agree what goes and what stays

- **Work from the record, never from memory**: `DEPENDENCIES.md` (`plan-and-prove`, Write the plan), checked against each host's own listing.
  Without a record, build the list first from the repository, its workflows, those listings, the keychain and the scheduler, and show it before removing anything.
- **Keep what the plan says is kept**; where it does not say, ask, recommending the plan, the records and every store's data.
- **One yes covers the reversible steps together** (a schedule disabled, a service paused, a page taken down that a redeploy restores), **and each irreversible one needs its own when it is reached**, naming the thing and what it holds: deleting a store, a bucket, a repository or an account, or revoking a credential.
- **An account the owner uses for anything else is never closed.**
- **With nobody present nothing is removed**: the list goes in the report.

## Take it down in order

1. **Stop what runs**, so nothing writes while the rest comes down.
2. **Take down what serves.**
3. **Archive what is kept** on the owner's machine, and check that it opens and its row counts match before the store is touched.
4. **Remove the stores, their shares and whatever else each account holds.**
5. **Revoke each credential at its issuer, show that a request with it is now refused, then delete its stored copies**, since deleting the copies alone leaves an old one working.
6. **Close the records**: each entry in `DEPENDENCIES.md` marked `removed <date>, confirmed by <command>`, and `PLAN.md` saying when it was retired and where its archive is.
7. **Where the whole project goes, archive the repository** rather than delete it, unless the owner asks, since it holds the plan and the records.

**A removal counts only once a command shows it gone**: a listing without it, a request refused, no run at the next scheduled time.
Report what is left standing, and why.
