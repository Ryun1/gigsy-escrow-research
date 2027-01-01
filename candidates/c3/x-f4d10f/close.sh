#!/bin/bash
# close.sh IDEA STATUS [ar close options]: closes an idea's entry with its memo, under its own claim
cd "$(dirname "$0")/../../.." || exit 1; X=candidates/c3/x-f4d10f; s=$1; st=$2; shift 2; l=$(grep "^$s	" $X/claims.tsv); id=$(cut -f2 <<<"$l"); tok=$(grep -oE 'token [0-9a-f]{32}' <<<"$l" | head -1 | cut -d' ' -f2)
bin/ar --session "x-$s" close "$id" "$st" --memo $X/$s/memo.md --claim-token "$tok" "$@" 2>&1 | tail -2 | cut -c1-300
