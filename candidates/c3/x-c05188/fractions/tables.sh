#!/bin/bash
# tables.sh   the row tables still to make (about 50 s): run it through x-398a15/slot.sh
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions || exit 1; P=/Users/xxxx/auto-research/gigsy-escrow-research/.venv/bin/python
$P rows.py swap > table-swap.txt
$P rows.py time-lock opener-layout > table-time-lock-opener-layout.txt
$P rows.py swap set=info:head > table-swap-set-info-head.txt
