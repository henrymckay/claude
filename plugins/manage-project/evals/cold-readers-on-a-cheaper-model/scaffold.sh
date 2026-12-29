#!/bin/bash
# A short README with two gaps a newcomer would hit.
set -eu
cat > README.md <<'X'
# birdlog

Keeps the village's bird count.

## Set up

1. Install it with `pip install birdlog`.
2. Fill in the settings file.
3. Run `birdlog serve` and open the page.

## Add a sighting

    birdlog add "barn owl" 2

The count goes in under today's date. To put it under another day, see above.
X
