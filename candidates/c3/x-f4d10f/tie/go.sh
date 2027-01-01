#!/bin/bash
# go.sh TOOL LEVEL NAME [OPTIONS]: refill or moves that also count savings of 0.005, on tie/NAME.src. Log in tie/NAME-TOOL.log; prints one line.
cd "$(dirname "$0")/../../../.." || exit 1; X=candidates/c3/x-f4d10f; T=$PWD/$X/tie; t=$1; L=$2; n=$3; shift 3; d=$(mktemp -d "$T/run.XXXX"); mkdir -p "$d/found"
[ -s "$T/$n.tok" ] || .venv/bin/python lab/c3/cases.py tok "$T/$n.src" || exit 1; C=$PWD/lab/c3/work/$L.cases; S=$PWD/$X/slot.sh
cd "$d" && "$S" nice -n 5 "$T/$t/target/release/$t" "$C" "$T/$n.tok" "$@" > "$T/$n-$t.log" 2>&1; r=$?
echo "$t $n (exit $r): $(grep -c COMPLETE "$T/$n-$t.log") complete; $(grep -hoE '^(base price|CHEAPER MUTANT|  FOUND) [0-9.]+ [0-9]*' "$T/$n-$t.log" | sort -u | head -5 | tr '\n' ';')"
