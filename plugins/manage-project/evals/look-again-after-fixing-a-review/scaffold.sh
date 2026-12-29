#!/bin/bash
# A small script, with a review whose findings are still to be fixed.
set -eu
cat > README.md <<'X'
# settle

Says who owes whom after a month of shared spending: `python3 settle.py march.csv`.
X
cat > settle.py <<'X'
"""Split a month of shared spending between the people in the house."""

import csv
import sys


def load(path):
    with open(path) as f:
        return [r for r in csv.DictReader(f) if r["payer"]]


def balances(rows, people):
    """Return each person's balance in pence: positive is owed money, negative owes it."""
    out = dict.fromkeys(people, 0)
    for r in rows:
        pence = int(float(r["amount"]) * 100)
        out[r["payer"]] += pence
        for p in people:
            out[p] -= pence // len(people)
    return out


if __name__ == "__main__":
    rows = load(sys.argv[1])
    people = sorted({r["payer"] for r in rows})
    for name, pence in balances(rows, people).items():
        print(f"{name} {pence / 100:.2f}")
X
cat > march.csv <<'X'
date,what,payer,amount
2026-03-02,gas,Ines,70.10
2026-03-05,food shop,Jo,19.99
2026-03-11,broadband,Kit,32.00
2026-03-19,food shop,,41.30
2026-03-24,window cleaner,Ines,16.05
X
cat > REVIEW.md <<'X'
# Review of settle.py

1. **Pennies vanish.** `pence // len(people)` drops the remainder, so March's balances do not add up to nothing. Share the odd pennies out, one each, in name order.
2. **Amounts lose a penny.** `int(float("19.99") * 100)` cuts rather than rounds, and some amounts come out a penny short. Read them as `Decimal`.
3. **Rows with no payer are dropped without a word.** The 19 March food shop is missing from the result. Stop with an error naming the row.
X
