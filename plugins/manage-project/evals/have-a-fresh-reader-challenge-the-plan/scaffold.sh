#!/bin/bash
# A drafted plan whose design does not suit the person the brief describes.
set -eu
cat > brief.md <<'X'
# What I asked for

Mum keeps missing bin day. The council swaps weeks round bank holidays and she loses track of which bin it is.
She's 84, lives alone, and gave her smartphone back because she couldn't get on with it. She has the landline, the telly and a printer my brother set up, which prints whatever I send it.
I want her to know, the evening before, which bin goes out. I'd like not to have to think about it once it's going.
The council puts the year's dates on its site as a calendar file.
X
cat > PLAN.md <<'X'
# binday

Remind Mum which bin goes out, the evening before.

## Brief

- **R1** The evening before a collection, she knows which bin it is.
- **R2** Bank-holiday changes are right.
- **R3** It runs without me.

## Design

### Inputs

- **Council calendar** — an `.ics` file, public, one event per collection, reissued each January and when dates change.

### Data flow

1. **Fetch** the calendar every night.
2. **Pick** tomorrow's collection, if there is one.
3. **Notify** at 18:00.

### Interface

- **A web app she adds to her home screen**, which shows the next bin in its colour and sends a push notification at 18:00.

### Runs on

- **The web app and its nightly job** — a free static host with scheduled functions.

### Decisions

- **D1 Push notifications** over email — seen at once, and free.
- **D2 A web app** over a native one — no app store.

## Milestones

To write.
X
