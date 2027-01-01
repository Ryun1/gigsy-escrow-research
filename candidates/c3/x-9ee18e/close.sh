#!/bin/bash
# close.sh KEY STATUS [ar close options]: closes this session's hypothesis KEY with KEY/memo.md, under its own claim
cd "$(dirname "$0")/../../.." || exit 1; X=candidates/c3/x-9ee18e; k=$1; st=$2; shift 2; l=$(grep "^$k	" $X/claims.tsv); id=$(cut -f2 <<<"$l"); tok=$(grep -oE '[0-9a-f]{32}' <<<"$l" | head -1)
bin/ar --session "x9ee-$k" close "$id" "$st" --memo $X/$k/memo.md --claim-token "$tok" "$@" 2>&1 | tail -3 | cut -c1-300
