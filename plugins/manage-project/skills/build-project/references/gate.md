# Gate a milestone

Detail for two checks of `SKILL.md`'s Gate it: the done-when check where the real input cannot be used as it is, and a figure worked out by a rule.
Read it once either arises, and in a library or a content repo before the first gate.

## Read the checks by what the project ships

For a library the real surface is its public API from a fresh interpreter; for a content repo the suite is the docs' lint and link check, the real run is using the content, and simplify is a read for duplication (`plan-project`'s `references/skeleton.md` reads the plan's headings the same way).

## Run the done-when check where real input is out of reach

- **Where the real input is unreachable** — a service down, a credential the user supplied refused — run on a recorded sample or a local stand-in, say so under Open and in the report, and leave unticked a milestone whose done-when needs the real thing; a blocker outside the code is not a failing gate, so the build goes on.
- **A check only the deployed surface can run**, such as a site deployed from the default branch alone, runs after the merge, with every other check passed on the branch first, and its pass ticks the milestone on `main`.

## Check a derived figure

`SKILL.md`'s Gate it says which figures need a source outside the project, and why.

- **Use the source the plan's Verification names, or look one up**: a worked example or table from the rule's publisher or the user, a reference tool, someone else's implementation; never the builder's own expected values, an earlier run or a reader's agreement.
- **Where none can be reached, correct the code from a published value you know well**, once a second form of the rule or a worked case bears it out: a known fault never waits for a page that will not load.
- **With only the rule's text to go on, a `reviewer` works a case from it before opening the code**: the gate's fresh reader on the full path, the final review's on the small one, the Verification line saying "case due" until then.
- **The session running the gate compares at least one case per rule**; a difference beyond the source's own rounding fails it.
- **Ticking is one edit in two places: the box, and a line per rule under Verification** with the source, its value and the project's, which the report repeats.
Write that line even where the box stays empty, since the next session reads the plan, not the reply.
- **Without an outside source the milestone still passes**, its line and the reply saying that the value came from memory and where to confirm it, or "not independently checked" and the reading it rests on.
