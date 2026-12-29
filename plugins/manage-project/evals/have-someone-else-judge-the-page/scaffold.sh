#!/bin/bash
# A planned project with a page left to make from a week of meals.
set -eu
cat > PLAN.md <<'X'
# mealboard

Shows the house what is for dinner. An old tablet on the kitchen wall, opened by hand, no internet.

Signed off 2026-11-08.

## Brief

- **R1** Keep the week's meals in one file anyone can edit.
- **R2** From the kitchen door, three metres away, you can read what tonight's dinner is and who is cooking.
- **R3** Closer up, the rest of the week, and who must not eat what.

## Decisions

- **D1 One file, `board.html`, no libraries** over a small app - the tablet is offline.
- **D2 Written from `week.json` by hand each Sunday** over a script - it takes a minute.

## Milestones

- [x] **M1 The week's file** - R1; `week.json`.
- [ ] **M2 The board** - R2, R3; done when `board.html` shows this week, tonight picked out.
X
cat > week.json <<'X'
{"tonight": "Tuesday", "week": [
 {"day": "Monday", "meal": "Lentil soup and bread", "cook": "Ines", "avoid": []},
 {"day": "Tuesday", "meal": "Aubergine and chickpea curry with coconut rice", "cook": "Jo", "avoid": ["Kit: nuts, so no cashews on top"]},
 {"day": "Wednesday", "meal": "Pasta", "cook": "Kit", "avoid": ["Ines: gluten, use the rice pasta"]},
 {"day": "Thursday", "meal": "Out", "cook": "", "avoid": []},
 {"day": "Friday", "meal": "Fish pie", "cook": "Ines", "avoid": ["Jo: no prawns"]}]}
X
