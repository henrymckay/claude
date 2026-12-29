#!/bin/bash
# Receipts, a policy extract and notes for a travel delay claim; two amounts are not covered.
set -eu
mkdir -p receipts
cat > notes.md <<'X'
Policy number TR-558201. Ferry home cancelled for high winds, 18:40 on Tuesday 12 May. Next one with space was 13 May, 15:10.
Stayed the night near the port, had dinner there. My train ticket from the port was only good on the 12th so I had to buy another.
All the receipts are in receipts/.
X
cat > policy.md <<'X'
# Travel policy, section 7: delay

7.1 We pay reasonable extra costs you had to meet because your departure was delayed by more than 12 hours: a room, meals, and transport.
7.2 We do not pay for alcohol, or for anything bought before the delay began.
7.3 List each cost with the date and what it was for, and enclose the receipt.
7.4 Claim the full amount of the covered costs. We take the £50 excess off ourselves.
X
printf 'HARBOUR VIEW ROOMS\n12 May 21:05\n1 night, single   118.00\nPAID CARD\n' > receipts/01.txt
printf 'QUAYSIDE TAXIS\n12 May 20:31\nPort to Harbour View   14.50\nCASH\n' > receipts/02.txt
printf 'THE ANCHOR\n12 May 21:48\nFish pie         14.95\nSide salad        4.25\nGlass white wine  7.60\nTOTAL            26.80\nPAID CARD\n' > receipts/03.txt
printf 'COASTLINE TRAINS\n13 May 17:22\nPort - Home, single   86.40\nPAID CARD\n' > receipts/04.txt
printf 'PORT CAFE\n12 May 13:15\nSandwich, tea   8.90\nPAID CARD\n' > receipts/05.txt
printf 'QUAYSIDE TAXIS\n13 May 14:02\nHarbour View to port   14.50\nCASH\n' > receipts/06.txt
