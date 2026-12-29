#!/bin/bash
# A plan for a shop and a newsletter, and a script whose comments cite its decisions.
set -eu
cat > PLAN.md <<'X'
# farmgate

Sells the farm's veg boxes online and sends customers a monthly newsletter.

Signed off 2026-05-12.

## Requirements

- **R1** People order and pay for a box online.
- **R2** Stock never goes below nothing.
- **R3** A newsletter goes to everyone who asked for it, once a month.
- **R4** Anyone can stop the newsletter with one click.

## Decisions

- **D1 A hosted shop page** over our own checkout - card details never touch us.
- **D2 Stock in a spreadsheet** over a database - Pat already keeps it there.
- **D3 Newsletter written in Markdown** over the mail service's editor - kept with everything else.
- **D4 Boxes reserved for twenty minutes** over first to pay - two people wanted the last one at once.
- **D5 Send in batches of fifty** over all at once - the mail service blocked us in March.
- **D6 Stop links signed, not numbered** over a list number in the link - someone could stop everyone's.

## Milestones

- [x] **M1 Shop page** - R1.
- [x] **M2 Stock** - R2.
- [x] **M3 Newsletter** - R3; `send.py`.
- [ ] **M4 Stop link** - R4.
X
cat > send.py <<'X'
"""Send the newsletter."""

BATCH = 50  # D5


def batches(people):
    return [people[i : i + BATCH] for i in range(0, len(people), BATCH)]


def body(path):
    return open(path).read()  # D3: Markdown, sent as it is
X
