#!/bin/bash
# file.sh KEY TITLE HYPOTHESIS PREDICTION MECHANISM: files and claims one hypothesis, recorded in claims.tsv for close.sh
cd "$(dirname "$0")/../../.." || exit 1; X=candidates/c3/x-9f68e4
id=$(bin/ar --session "x9f6-$1" entry new --track research "$2" --hypothesis "$3" --prediction "$4" --mechanism "$5" --impact 0.01 --confidence 0.15 --cost 1 2>&1 | grep -oE 'Q[0-9]+' | head -1); [ -n "$id" ] || { echo "no id for $1"; exit 1; }
c=$(bin/ar --session "x9f6-$1" claim "$id" --why "$2" --max-runs 1 2>&1 | grep -oE 'token [0-9a-f]{32}' | head -1); printf '%s\t%s\t%s\n' "$1" "$id" "$c" >> $X/claims.tsv; echo "$1 $id ${c:+claimed}"
