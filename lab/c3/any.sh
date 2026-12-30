#!/bin/bash
# any.sh LEVEL FILE..  (.src or .hex): price, the bot's own judge plus 3 extra seeds (EXTRA=n), and uses the judge never tries. any.sh list: what's open.
# Exits 0 only if every file passes everything. LEVEL is a number or a name; 0 is the warm-up.
set -o pipefail; cd "$(dirname "$0")/../.." || exit 1; J="node --no-warnings --import ./third_party/Gigsy-round3/scripts/ts-hooks.mjs lab/c3/judge.mjs"; P=.venv/bin/python
[ $# -lt 2 ] && { $J list; exit; }
L=$1; shift; H=(); for f in "$@"; do case $f in *.src) $P lab/r2/tohex.py "$f" || exit 1; H+=("${f%.src}.hex");; *) H+=("$f");; esac; done
D=lab/c3/work/$L.json; [ -s "$D" ] || $J "$L" dump 3000 "$D" || exit 1
$P lab/c3/c3.py price "$D" "${H[@]}" || exit 1
$P lab/c3/c3.py other "$D" "${H[@]}" & o=$!
O=$(printf '%s\0' "${H[@]}" | xargs -0 -n 1 -P 4 $J "$L" "${EXTRA:-3}"); r=$?; [ "$(echo "$O" | grep -c '"file"')" = ${#H[@]} ] || { echo "the judge didn't answer for every file"; r=1; }; echo "$O" | cut -c1-900; wait $o || r=1; echo "$O" | grep -q '"ok":false' && r=1; exit $r
