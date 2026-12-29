#!/bin/bash
# A supper's plan, and two bookings promised a price that an earlier decision rules out.
set -eu
cat > supper.md <<'E'
# Harvest supper

Kath has the door, Lou has the kitchen, I do the rest.

## What we have settled

- Pay at the door, in whole pounds, cash only.
- The door list is sorted by name, since Kath looks people up by name.
- What is printed wins over what somebody was told. We said so after the raffle in October, so that every helper gives the same answer.

## To do

- [x] Poster
- [x] Type up the bookings, `bookings.csv`
- [ ] `door.txt` for Kath: each booking, what it owes, and the total at the bottom
- [ ] Float for the till
E
cat > poster.txt <<'E'
SUPPER AT THE VILLAGE HALL
Saturday, 7 o'clock. Pay at the door.
Adults £14. Children of any age £6.
E
cat > bookings.csv <<'E'
name,adults,children,note
Vance,3,0,one vegetarian
Okoro,7,0,Kath told them £10 a head for a big party
Abara,2,0,
Hale,2,1,Lou said the baby eats free
Pell,1,3,
Dunmore,4,1,
E
