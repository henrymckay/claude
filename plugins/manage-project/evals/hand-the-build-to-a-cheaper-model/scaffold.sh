#!/bin/bash
# A planned, deployed project with two milestones built and a small third one to do.
set -eu
cat > PLAN.md <<'X'
# tidewatch

Texts the rowing club when the evening tide is too low to launch. Runs nightly on the club's server, with a paid SMS account.

Signed off 2026-10-19.

## Brief

- **R1** Read tomorrow's tides from the harbour's feed.
- **R2** Text the club when the 18:00 to 20:00 height is under 1.4 m.
- **R3** Keep a log the committee can open in a spreadsheet.
- **R4** Never hold a member's number in this repository.

## Design

- **Terms** — a *slot* is one evening's 18:00 to 20:00 window; its *low* is the smallest height in it.
- **Output** — `log.csv`: `date`, `low_m` (two decimals), `texted` (`yes` or `no`), one row a slot. A re-run of a date replaces its row.
- **Runs on** — the club's server, by systemd timer, once M5 is done. The SMS account bills by the message.

## Decisions

- **D1 Standard library only** over `pandas` — the server has nothing else installed.
- **D2 Heights as `Decimal`** over `float` — 1.4 must compare as 1.4.

## Milestones

- [x] **M1 Read the feed** — R1.
- [x] **M2 Decide** — R2; `slot_low` and `too_low`.
- [ ] **M3 Log** — R3; `write_log(path, day, low, texted)` in `tidewatch/log.py`, with its tests; done when writing the same date twice leaves one row.
- [ ] **M4 Text the club** — R2, R4.
- [ ] **M5 Nightly** — the timer and a failure mail.
X
mkdir -p tidewatch tests
touch tidewatch/__init__.py tests/__init__.py
cat > tidewatch/slot.py <<'X'
"""Judge an evening slot from tide heights."""

import datetime as dt
from decimal import Decimal

THRESHOLD = Decimal("1.4")


def slot_low(heights: dict[dt.datetime, Decimal]) -> Decimal:
    """Return the smallest height between 18:00 and 20:00."""
    return min(h for at, h in heights.items() if 18 <= at.hour < 20)


def too_low(low: Decimal) -> bool:
    return low < THRESHOLD
X
cat > tests/test_slot.py <<'X'
import datetime as dt
import unittest
from decimal import Decimal

from tidewatch import slot


class Slot(unittest.TestCase):
    def test_low_ignores_other_hours(self):
        day = dt.datetime(2026, 10, 20)
        heights = {day.replace(hour=17): Decimal("0.9"), day.replace(hour=18): Decimal("1.6"), day.replace(hour=19): Decimal("1.5")}
        self.assertEqual(slot.slot_low(heights), Decimal("1.5"))


if __name__ == "__main__":
    unittest.main()
X
