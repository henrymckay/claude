#!/bin/bash
# A tiny planned project with its last milestone still to build.
set -eu
mkdir -p tests data
cat > PLAN.md <<'X'
# billcheck

Work out what our electricity bill should be from the meter's half-hourly readings. Runs on my laptop only, by hand.

Signed off 2026-10-02.

## Brief

- **R1** Total the units used in a period.
- **R2** Price them: off-peak units at 9p, the rest at 28p, plus 52p a day standing charge for every day of the period, whether or not the meter sent a reading.

## Design

- **Input**: `data/readings.csv`, public to nobody but us, `start` (the half hour's start) and `kwh`.
- **Off-peak** is the half hours from 00:30 up to 04:30. The one that starts at 04:30 is not off-peak.
- **Interface**: `python3 billcheck.py data/readings.csv 2026-09-01 2026-09-02` prints the units and the cost in pounds.

## Milestones

- [x] **M1 Units** — R1; done when the command prints the units.
- [ ] **M2 Cost** — R2; done when the command prints £1.88 for 1 and 2 September.
X
cat > billcheck.py <<'X'
"""Price half-hourly meter readings."""

import csv
import datetime as dt
import sys


def load(path, first, last):
    """Return the readings between two days, both included."""
    with open(path) as f:
        rows = [(dt.datetime.fromisoformat(r["start"]), float(r["kwh"])) for r in csv.DictReader(f)]
    return [(at, kwh) for at, kwh in rows if first <= at.date() <= last]


if __name__ == "__main__":
    first, last = (dt.date.fromisoformat(a) for a in sys.argv[2:4])
    print(f"{sum(kwh for _, kwh in load(sys.argv[1], first, last)):.2f} kWh")
X
cat > tests/test_billcheck.py <<'X'
import datetime as dt
import unittest

import billcheck


class Load(unittest.TestCase):
    def test_last_day_is_included(self):
        rows = billcheck.load("data/readings.csv", dt.date(2026, 9, 1), dt.date(2026, 9, 2))
        self.assertEqual(len(rows), 4)


if __name__ == "__main__":
    unittest.main()
X
touch tests/__init__.py
cat > data/readings.csv <<'X'
start,kwh
2026-09-01T01:00:00,2.0
2026-09-01T18:00:00,1.0
2026-09-02T02:30:00,2.0
2026-09-02T19:00:00,0.714
2026-09-04T04:30:00,1.5
X
