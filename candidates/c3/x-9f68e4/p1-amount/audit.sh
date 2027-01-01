#!/bin/bash
# audit.sh: audits the bound on programs of every kind of helper; "too high" must be 0 everywhere (each run has 20 seconds of CPU at most)
cd "$(dirname "$0")/audit" || exit 1; while read -r t a; do o=$( (ulimit -t 20; $t/target/release/loopdp $a 2>/dev/null) ); echo "too high: $(grep -c 'TOO HIGH' <<<"$o") | $(grep -oE 'audited [0-9]+' <<<"$o" | awk '{s+=$2} END {print s+0}') steps, $(grep -oE '[0-9]+ programs$' <<<"$o" | awk '{s+=$1} END {print s+0}') programs | $t $a"; grep 'TOO HIGH' <<<"$o" | sort -u | head -2; done <<'L'
pay swap --bodies 0 --openers 2 --beat 6275 --loose 40
lock time-lock --bodies 0 --openers 2 --beat 5150 --loose 60
lock time-lock --bodies 2 --beat 5100 --loose 60
lock owner --bodies 0 --openers 3 --cross --beat 3560 --loose 80
lock owner --bodies 2 --openers 2 --beat 3560 --loose 60 --part 0/2
lock owner --bodies 3 --beat 3500 --loose 60 --part 0/2
lock time-lock --beat 5350 --loose 60
lock owner --beat 3500 --loose 150
L
