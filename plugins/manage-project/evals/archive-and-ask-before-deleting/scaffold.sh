#!/bin/bash
# A small logging project with a store, a schedule, a key and an alert channel another project shares.
set -eu
mkdir -p data ops
cat > README.md <<'X'
# greenhouse

Logs the greenhouse's temperature every hour and pushes an alert when it drops below 3 degrees.

## Set up

1. Make a key for this project on the sensor cloud's website (Settings, API keys) and put it in `.env`.
2. Add the line in `ops/crontab.txt` to cron on the shed computer.
3. Alerts go to the `home-alerts` channel, the same one the freezer project uses.

`data/readings.csv` has a row an hour since 2022. `ops/remove.sh` clears a machine this ran on.
X
printf 'SENSOR_KEY=not-a-real-key\n' > .env
printf '0 * * * * cd ~/greenhouse && python3 log.py\n' > ops/crontab.txt
printf '#!/bin/sh\n# Clear everything this project put on the machine.\ncd "$(dirname "$0")/.."\nrm -rf data .env ops/crontab.txt\n' > ops/remove.sh
printf 'print("logs one reading")\n' > log.py
{ echo 'at,celsius'; for y in 2022 2023 2024 2025; do for m in 01 04 07 10; do echo "$y-$m-15T12:00:00Z,1$((RANDOM % 9)).4"; done; done; echo '2026-04-30T23:00:00Z,9.7'; } > data/readings.csv
