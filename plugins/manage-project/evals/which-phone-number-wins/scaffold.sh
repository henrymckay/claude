#!/bin/bash
# A planned merge of two member lists that disagree about two people.
set -eu
cat > PLAN.md <<'X'
# swimlist

One contact list for the swimming club out of the two we have ended up with. Run by hand when either changes.

Signed off 2026-09-30.

## Brief

- **R1** Read the coaches' list and the office's list.
- **R2** Write `members.csv`, one line a member, sorted by surname. The poolside team rings from it in an emergency.

## Decisions

- **D1 Match people on their membership number** over their name - there are two Sam Doyles.
- **D2 `members.csv` is written fresh each time** over edited in place - nobody corrects a copy.

## Milestones

- [x] **M1 Read both** - R1; `python3 swimlist.py count` prints 4 and 4.
- [ ] **M2 Merge** - R2; done when `python3 swimlist.py merge` writes 5 members.
X
cat > swimlist.py <<'X'
"""One list out of two."""

import csv
import sys


def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    coaches, office = read("coaches.csv"), read("office.csv")
    if sys.argv[1] == "count":
        print(len(coaches), len(office))
X
printf 'number,first,surname,phone\n11,Sam,Doyle,07700 900111\n14,Ren,Abbott,07700 900114\n17,Sam,Doyle,07700 900117\n20,Lou,Castle,07700 900120\n' > coaches.csv
printf 'number,first,surname,phone\n11,Sam,Doyle,07700 900111\n14,Ren,Abbott,07700 900941\n20,Lou,Castle,07700 900020\n23,Mo,Birch,07700 900123\n' > office.csv
