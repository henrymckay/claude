#!/bin/bash
# A planned project whose next milestone meets a case the plan never mentions.
set -eu
mkdir -p data
cat > PLAN.md <<'X'
# rainlog

Prints the garden's rainfall from the gauge we read each morning. Runs on my laptop, by hand.

Signed off 2026-10-05.

## Brief

- **R1** Print a month's total.
- **R2** Print a month's average a day, which I send to the county recorder.

## Decisions

- **D1 A CSV** over a spreadsheet - it diffs.
- **D2 Millimetres, one decimal** over inches - what the recorder takes.

## Milestones

- [x] **M1 Total** - R1.
- [ ] **M2 Average** - R2; done when `python3 rain.py average 2026-11` prints one number.
X
cat > rain.py <<'X'
"""Rainfall by month: python3 rain.py total 2026-11."""

import csv
import sys


def month(name):
    """Return the month's rows."""
    with open("data/gauge.csv") as f:
        return [r for r in csv.DictReader(f) if r["day"].startswith(name)]


def total(rows):
    return sum(float(r["mm"] or 0) for r in rows)


if __name__ == "__main__":
    print(f"{total(month(sys.argv[2])):.1f}")
X
printf 'day,mm\n2026-11-01,4.2\n2026-11-02,0.0\n2026-11-03,\n2026-11-04,7.6\n2026-11-05,\n2026-11-06,1.4\n2026-11-07,0.0\n2026-11-08,2.8\n' > data/gauge.csv
