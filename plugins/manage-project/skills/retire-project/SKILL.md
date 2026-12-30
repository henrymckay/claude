---
name: retire-project
description: >-
  How to tear a project down when it is retired — the teardown read from its
  dependency record, what runs stopped first, data archived before any store
  goes, credentials revoked at the issuer, each removal confirmed by a
  command, irreversible steps confirmed one by one, and the plan and records
  kept. Load it before the first step that retires a project or removes what
  it created — even if the user just says "tear it down" or "delete everything
  it made".
---

# Retire the project

Takes a finished or abandoned project off every account it touched, losing nothing worth keeping and leaving nothing that still runs, bills or can sign in.
Follow the project's own teardown notes where it has them; the rules in bold hold either way.

- **Work from the record, never from memory**: `DEPENDENCIES.md` (`build-project`, Keep the records), and the plan's Teardown line for what is kept.
Without a record, build the list first from the repository, its workflows, each host's own listing, the keychain and the scheduler, and show it before removing anything; without a Teardown line, ask, recommending that the plan, the records and every store's data are kept.
- **One yes covers the reversible steps together** (a schedule disabled, a service paused, a page taken down that a redeploy restores), **and each irreversible one needs its own when it is reached**, naming the thing and what it holds: deleting a store, a bucket, a repository or an account, or revoking a credential.
An account the owner uses for anything else is never closed, and with nobody present nothing is removed: the list goes in the report.

## Take it down in order

1. **Stop what runs**, so nothing writes while the rest comes down.
2. **Take down what serves.**
3. **Archive what is kept** on the owner's machine, and check that it opens and its row counts match before the store is touched.
4. **Remove the stores, their shares and whatever else each account holds.**
5. **Revoke each credential at its issuer, show that a request with it is now refused, then delete its stored copies**, since deleting the copies alone leaves an old one working.
6. **Archive the repository** rather than delete it, unless the owner asks, since it holds the plan and the records.

**A removal counts only once a command shows it gone**: a listing without it, a request refused, no run at the next scheduled time.
Mark each entry in `DEPENDENCIES.md` `removed <date>, confirmed by <command>` and close `PLAN.md` with when it was retired and where its archive is, before the repository is archived; report what is left standing, and why.
