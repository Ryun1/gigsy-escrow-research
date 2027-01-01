#!/bin/bash
cd "$(dirname "$0")"; C=candidates
./run.sh escrow $C/c3/coord-f46f26/repair/ctl-esc.src ctl-esc 10288.6 --lo 4 --hi 24 --slack 22 --secs 6 --total 60
./run.sh escrow $C/r2-steps/UNSAFE-o1-trap.src ctl-o1 10330 --lo 12 --hi 36 --slack 17 --secs 8 --total 100
./run.sh escrow $C/r2-steps/UNSAFE-o1-trap.src ctl-o1k 10330 --kept 1 --lo 12 --hi 30 --slack 17 --secs 5 --total 120
