#!/bin/bash
# floats.sh SECONDS: the one-redeemer check put at every place of shop, swap and counter, then the wide refill round it; resumable
cd "$(dirname "$0")"; [ wide/target2/release/refill -nt wide/src/m.rs ] || (cd wide && CARGO_TARGET_DIR=target2 cargo build --release -j 2 >/dev/null 2>&1); P=../../../../.venv/bin/python; t=$1
C='(case [#tailList [#unMapData [#headList [#dropList 8 X]]]] error E)'
$P float.py swap run/swap-noM.src "${C/X/t}" 847 fl-swap --kept 1 --hi 54 --secs 3 --each 25 --total $((t/3))
$P float.py shop run/shop-noM.src "${C/X/t}" 787 fl-shop --kept 1 --hi 54 --secs 3 --each 25 --total $((t/3))
$P float.py counter run/counter-noM.src "${C/X/T}" 975 fl-counter --kept 1 --hi 54 --secs 3 --each 25 --total $((t/3))
