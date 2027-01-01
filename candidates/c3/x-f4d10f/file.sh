#!/bin/bash
# file.sh IDEA TITLE HYPOTHESIS PREDICTION MECHANISM: files, claims and records an idea in claims.tsv, for close.sh
cd "$(dirname "$0")/../../.." || exit 1; X=candidates/c3/x-f4d10f
id=$(bin/ar --session "x-$1" entry new --track research "$2" --hypothesis "$3" --prediction "$4" --mechanism "$5" --impact 0.01 --confidence 0.4 --cost 1 2>&1 | grep -oE 'Q[0-9]+' | head -1); [ -n "$id" ] || { echo "no id for $1"; exit 1; }
c=$(bin/ar --session "x-$1" claim "$id" --why "$2" --max-runs 1 2>&1 | tr '\n' ' '); printf '%s\t%s\t%s claim %s\n' "$1" "$id" "$id" "$c" >> $X/claims.tsv; echo "$1 $id"
