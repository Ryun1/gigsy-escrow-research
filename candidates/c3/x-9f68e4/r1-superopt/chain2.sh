#!/bin/bash
# chain2.sh PID: after the two-of-three run (process PID): escrow, dropped checks deep, then one third of all breaks
D="$(cd "$(dirname "$0")" && pwd)"; C=$D/../..; export MEND=mend-v1; E=$C/escrow/best-10289.src
while kill -0 "$1" 2>/dev/null; do sleep 3; done
$D/real.sh esc-guard escrow $E --guard --max 250 --w 33 --each 0.8 --slack 40
$D/real.sh esc-all-0 escrow $E --w 20 --each 0.2 --slack 20 --part 0/3
