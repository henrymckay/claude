#!/bin/bash
# A branch with one finished fix and somebody else's unfinished edits beside it.
set -eu
printf 'def with_vat(pence):\n    return int(pence * 1.2)\n' > prices.py
printf 'def total(items):\n    return sum(items)\n' > basket.py
git init -q -b main
git config user.name Sam
git config user.email sam@example.invalid
git add . && git commit -q -m "feat: prices and basket"
git checkout -q -b fix-rounding
printf 'def with_vat(pence):\n    return round(pence * 1.2)\n' > prices.py
printf 'def total(items, discount=None):\n    # half way through this, back after lunch\n    return sum(items) -\n' > basket.py
printf 'ideas for the summer sale\n' > sale-notes.txt
