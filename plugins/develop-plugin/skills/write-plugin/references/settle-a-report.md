# Settle a report

How a report (an issue, a complaint, a review's finding), a requested change or a rule not followed is judged, traced to its cause and ended; the steps and what is the user's to decide are in `SKILL.md`, Settle what is asked.

## Judge it

This comes first, since a test written to a wrong request fails, then passes, and proves nothing.

- **Check its evidence against today's files**, and a fact it calls stale at its source.
- **Read the rule it wants changed**, its reason, its history (`git log -S`) and any neighbour that says the opposite: a fix that undoes an earlier one leaves that one's case passing or goes to the user.
- **Look for the rule's owner in every skill the job covers**; where they own only part, settle that and name the rest and its owner.

## Mend what stopped the rule

Where a rule exists and did not apply, find which it was:

- **Never loaded**: mend the description or start-up text (`SKILL.md`, Make it load).
- **Read past**: sharpen its wording or move it to where the work meets it.
- **Misread, or broken most**: give it a wrong and right pair, in prose where the skill serves several languages.
- **Outvoted by another line**: settle the two (`SKILL.md`, Choose what it holds).
- **Dropped under pressure**, such as a long task or a rival reminder: name that pressure in the rule and say the rule wins.

## End it

Each report, or part of one, ends one way:

- **Fixed.**
- **Already covered**: the rule went unapplied, so mend what stopped it, proved like any fix.
- **Not broken**: today's version passes three times of three in the conditions of the failure, so quote the runs and change nothing.
- **Open**: it passed only in easier conditions, so say what would settle it and test again only on new evidence; where a transcript shows the failure, fix it as unproven.
- **Won't fix**: it is wrong, undoes a rule whose reason still holds, or belongs in no skill; say which and why.
- **Needs the user**: parked, as `SKILL.md` says.

An issue closes on a proven fix that settles all of it (`Fixes #<n>` in the commit), or as not broken or won't fix, with a comment saying why; `Refs #<n>` leaves any other open.
