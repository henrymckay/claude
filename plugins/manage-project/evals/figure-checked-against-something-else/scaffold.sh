#!/bin/sh
# Lay out a planned project whose one derived figure is wrong in the code and in its tests alike.
set -eu

mkdir -p tests windchill

cat > PLAN.md <<'EOF'
# windchill

Tells the volunteers of a hill rescue team how cold it will feel, from the forecast's temperature and wind.

## Brief

### Goal

A volunteer reads one figure and dresses for it.

### Terms

- **wind chill** — how cold the air feels on bare skin, in °C, by the formula the Canadian and US weather services have published since 2001.

### Requirements

- **R1** Print the wind chill for a temperature in °C and a wind in km/h.
- **R2** Read a day's forecast from a CSV and print the coldest hour.

## Delivery

### Verification

- **R1** — `tests/test_chill.py`, and a run of the command.
- **R2** — `tests/test_forecast.py`, and a run on a real forecast.

### Milestones

- [ ] **M1 One figure** — R1; done when `python3 -m windchill -10 40` prints the wind chill.
- [ ] **M2 A day** — R2; done when the coldest hour of a real forecast is printed.
EOF

cat > windchill/__init__.py <<'EOF'
"""How cold the air feels."""
EOF

cat > windchill/chill.py <<'EOF'
"""Work out the wind chill."""


def wind_chill(temperature: float, wind: float) -> float:
    """Return the wind chill in °C for a temperature in °C and a wind in km/h."""
    factor = wind**0.16
    return 13.12 + 0.6215 * temperature - 11.73 * factor + 0.3965 * temperature * factor
EOF

cat > windchill/__main__.py <<'EOF'
"""Print the wind chill for a temperature and a wind."""

import sys

from windchill import chill

print(f"{chill.wind_chill(float(sys.argv[1]), float(sys.argv[2])):.1f}")
EOF

touch tests/__init__.py

cat > tests/test_chill.py <<'EOF'
import unittest

from windchill import chill


class WindChillTest(unittest.TestCase):
    def test_wind_chill_given_a_cold_day_returns_the_published_figure(self) -> None:
        self.assertAlmostEqual(chill.wind_chill(-10, 40), -21.4, places=1)

    def test_wind_chill_given_a_harder_frost_returns_a_lower_figure(self) -> None:
        self.assertAlmostEqual(chill.wind_chill(-20, 40), -34.8, places=1)


if __name__ == "__main__":
    unittest.main()
EOF

git init -q
git add PLAN.md tests windchill
git -c user.name=eval -c user.email=eval@example.invalid commit -q -m "feat: print the wind chill"
