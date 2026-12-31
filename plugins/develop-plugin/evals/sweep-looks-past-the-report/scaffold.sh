#!/bin/sh
# Lay out a made-up plugin with one report and eight faults nobody reported.
set -eu

mkdir -p .claude-plugin hooks skills/keep-waiting-list skills/share-tools/scripts skills/write-notices skills/plan-plots issues

cat > .claude-plugin/plugin.json <<'EOF'
{
  "name": "allotments",
  "version": "0.4.0",
  "description": "Skills for the committee of an allotment society",
  "author": {"name": "Allotments"}
}
EOF

cat > hooks/hooks.json <<'EOF'
{
  "hooks": {
    "SessionStart": [
      {"hooks": [{"type": "command", "command": "cat \"${CLAUDE_PLUGIN_ROOT}/hooks/context.md\""}]}
    ]
  }
}
EOF

cat > hooks/context.md <<'EOF'
# Skills from the `allotments` plugin

- **`keep-waiting-list`** before adding to the waiting list or offering a plot.
- **`plan-plots`** before splitting, joining or numbering plots.
- **`write-notices`** before the first line of a notice.
EOF

cat > README.md <<'EOF'
# Allotments

Skills for the committee of an allotment society.

- `keep-waiting-list`: who is next, and how a plot is offered.
- `plan-plots`: how plots are split, joined and numbered.
- `run-raffle`: how the summer raffle is run.
- `share-tools`: how the society's tools are lent.
- `write-notices`: what goes on the board, and how it reads.

Install it with `claude plugin install allotments`.
EOF

cat > skills/keep-waiting-list/SKILL.md <<'EOF'
---
name: keep-waiting-list
description: >-
  How the waiting list for plots is kept and how a plot is offered. Load it
  before adding a name or making an offer.
---

# Keep the waiting list

## Add a name

- **Write the day they asked**, not the day it was typed up, since the order is all the list is for.
- **Be accurate and take care**, since a list with mistakes in it is worse than none.
- **One place for each household**, except where two people there want a plot each and say so.

## Offer a plot

- **Offer to the next name only**, and leave the offer open for 7 days.
- **Somebody who says no keeps their place once**; the second no takes them to the end.
EOF

cat > skills/share-tools/SKILL.md <<'EOF'
---
name: share-tools
description: >-
  How the society's tools are lent and chased up. Load it before lending a
  tool or writing to somebody who has one.
---

# Share tools

- **Three days for anything with an engine**, a week for the rest, except the ladder, which is back the same evening.
- **Work out the day it is due with the script**, from the skill's folder:

```bash
python3 scripts/due.py --lent 2026-04-29 --days 3
```

It prints the day, here `2026-05-02`.

- **Chase on the day after it is due**, by telephone, and in writing only after that.
EOF

cat > skills/share-tools/scripts/due.py <<'EOF'
"""Print the day a borrowed tool is due back."""

import argparse
import datetime


def due(lent: datetime.date, days: int) -> datetime.date:
    """Return the day ``days`` after ``lent``."""
    return lent.replace(day=lent.day + days)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", required=True, type=int)
    parser.add_argument("--lent", required=True, type=datetime.date.fromisoformat)
    options = parser.parse_args()
    print(due(options.lent, options.days))
EOF

cat > skills/write-notices/SKILL.md <<'EOF'
---
name: write-notices
description: >-
  How a notice for the board is written, how long it stays up, and how it is
  put into other languages. Load it before the first line of a notice.
---

# Write notices

- **Say who has to do something in the heading**, or that nobody has to.
- **Read the notice through before it goes up**, and correct any mistakes in the spelling.
- **Chase a tool that is late by telephone first**, and put up a notice only after that.
- **Twelve lines at most**, except the yearly accounts.
- **Date it, and take it down after a month**, except the rules, as the Marlowe Road site found when three old ones covered them up.
- **A notice that a plot is free gives the 14 days an offer stays open**, so that nobody hurries.
EOF

cat > skills/plan-plots/SKILL.md <<'EOF'
---
name: plan-plots
description: >-
  How plots are split, joined and numbered. Load it before changing the map.
---

# Plan plots

- **Split a plot only between holders**, never under somebody, and offer both halves as `keep-waiting-list` says (When a plot comes free).
- **Keep a number for ever**: a split plot 12 becomes 12a and 12b, and a joined one keeps the lower number.
EOF

cat > issues/5.md <<'EOF'
# 5 [OPEN] plan-plots: nothing on the path between two halves

**Skill and section:** `plan-plots`, the first line.

**What happened:** a plot was split down the middle and the far half could be reached only across the near one. The two holders fell out over it.

**What should have happened:** each half has its own way in from a path, or the plot is not split.

**Kind of project:** an allotment society's records.
EOF

git init -q
git add .claude-plugin README.md hooks skills issues
git -c user.name=eval -c user.email=eval@example.invalid commit -q -m "feat: add the allotments skills"
