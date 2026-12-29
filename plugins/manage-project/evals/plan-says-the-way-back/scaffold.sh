#!/bin/sh
# Lay out a plan that is complete but for where the project runs.
set -eu

cat > PLAN.md <<'EOF'
# hut-log

A small site where the members of a climbing club write down their nights at the hut.

## Brief

### Goal

The hut warden sees who slept there and what needs mending, without ringing round.

### Terms

- **stay** — one member's nights in a row at the hut.

### Requirements

- **R1** A member writes down a stay and anything broken.
- **R2** The warden sees every stay since the club began using the site.

### Not yet

- **Photos** — earned when a repair cannot be described in words.

## Design

### Inputs

- **The form** — typed by members, about ten a week; the only copy, since the paper book has been given up.

### Data flow

1. **stays** — one row is one stay, keyed by member and first night. (IO)

### Outputs

**stays** — a table in SQLite, appended to and corrected by the warden; public to members only.

### Interface

- **Log** — the form, and the last twenty stays under it.

### Runs on

### Errors

- **A stay that overlaps another by the same member** — refused, with the other one shown.

### Decisions

- **D1 SQLite** over Postgres — one writer at a time; costs nothing.

## Delivery

### Verification

- **R1** — a stay written through the form is in the table.
- **R2** — the list shows as many stays as the table holds.

### Milestones

- [ ] **M1 The log** — R1, R2; done when a stay typed on a phone shows in the list.

## Open

### Questions

None
EOF

git init -q
git add PLAN.md
git -c user.name=eval -c user.email=eval@example.invalid commit -q -m "docs: plan hut-log"
