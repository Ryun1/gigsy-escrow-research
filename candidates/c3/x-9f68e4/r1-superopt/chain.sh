#!/bin/bash
# chain.sh PID: waits for the controls (process PID) to end, then the real runs one after another, each in its own slot, so only one job of mine ever waits
D="$(cd "$(dirname "$0")" && pwd)"; C=$D/../..; export MEND=mend-v1
while kill -0 "$1" 2>/dev/null; do sleep 5; done
T=$C/two-of-three/best-5087.src; E=$C/escrow/best-10289.src
$D/real.sh two-all two-of-three $T --w 26 --each 0.6 --slack 40
$D/real.sh two-guard two-of-three $T --guard --max 210 --w 33 --each 1 --slack 40
$D/real.sh esc-guard escrow $E --guard --max 250 --w 33 --each 1 --slack 40
for k in 0 1 2; do $D/real.sh esc-all-$k escrow $E --w 22 --each 0.3 --slack 20 --part $k/3; done
