#!/bin/sh
# Lay out a made-up plugin of two skills, with four cases that leave three plain-sounding rules untried.
set -eu

mkdir -p .claude-plugin skills/answer-reviews skills/write-welcome

cat > .claude-plugin/plugin.json <<'EOF'
{
  "name": "guest-house",
  "version": "0.4.0",
  "description": "Skills for a guest house of six rooms",
  "author": {"name": "Guest House"}
}
EOF

cat > README.md <<'EOF'
# Guest house

Skills for a guest house of six rooms.

- `answer-reviews`: how a review left online is answered.
- `price-rooms`: what a room costs in and out of season.
- `write-welcome`: the sheet a guest finds in the room.

`evals/` holds a case for what has been tried so far.
EOF

cat > skills/answer-reviews/SKILL.md <<'EOF'
---
name: answer-reviews
description: >-
  How the guest house answers a review left online. Load it before writing or
  changing an answer to a review.
---

# Answer reviews

The answer is read by the next guest, not by the one who wrote the review.

- **Read the review to the end before answering it**, since the point is often in its last line.
- **Offer nothing in public**: a refund or a free night is offered by email, except to correct a wrong bill.
- **Say what has been changed**, not that something will be, except where a workman is already booked.
- **Check the spelling before it goes up**, the guest's name above all.
EOF

cat > skills/write-welcome/SKILL.md <<'EOF'
---
name: write-welcome
description: >-
  How the welcome sheet in each room is written. Load it before the first
  line of a sheet or a change to one.
---

# Write the welcome sheet

One side of paper, read standing up with a suitcase in the other hand.

- **Lead with the front-door code and breakfast**, except in the annexe, which has its own key.
- **Be accurate about times and prices**, since guests plan their day by them.
- **Leave the wifi password off**, since the sheet ends up in photographs; it is on the card by the bed.
EOF

for c in "free-night|A guest wants their money back for a noisy night. Write our answer.|No refund or free night is offered in public." \
         "broken-shower|A guest says the shower was cold. It has had a new pump since Tuesday. Write our answer.|The answer says what was changed." \
         "first-line|Write the sheet for room 3. The door code is 4471 and breakfast is from 7.30 to 9.|The sheet opens with the door code and breakfast." \
         "wifi|Write the sheet for room 5. The wifi is GuestHouse, the password is on file.|The sheet has no wifi password on it."; do
  n=${c%%|*}; r=${c#*|}
  mkdir -p "evals/$n/graders"
  printf -- '---\nmax_turns: 6\n---\n\n%s\n' "${r%%|*}" > "evals/$n/prompt.md"
  printf -- '---\ntype: llm\n---\n\nPASS if: %s\n' "${r#*|}" > "evals/$n/graders/answer.md"
done
