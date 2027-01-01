#!/bin/bash
# close.sh KEY FOLDER STATUS [ar close options]: closes a hypothesis with its folder's memo, under its own claim
cd "$(dirname "$0")/../../.." || exit 1; X=candidates/c3/x-398a15; k=$1; f=$2; st=$3; shift 3; l=$(grep "^$k	" $X/claims.tsv); id=$(cut -f2 <<<"$l"); tok=$(grep -oE '[0-9a-f]{32}' <<<"$l" | head -1)
bin/ar --session "x398-$k" close "$id" "$st" --memo $X/$f/memo.md --claim-token "$tok" "$@" 2>&1 | tail -2 | cut -c1-250
