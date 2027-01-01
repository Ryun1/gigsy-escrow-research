#!/bin/bash
# polish.sh NAME LOG.. : the finds in mend's logs (cheapest first, one per price, at most 12) as starts for lab/c3's moves search, 200 s in one slot. Log in real/polish-NAME.log
D="$(cd "$(dirname "$0")" && pwd)"; R="$(cd "$D/../../../.." && pwd)"; N=$1; shift; W=$D/polish/$N; mkdir -p "$W"
grep -hE '^  (BEST|find)' "$@" | sort -t' ' -k4 -n | awk '!s[$2" "$3]++' | sort -k6 -n | head -12 | sed 's/^[^:]*: //' > "$W/list.txt"; i=0; : > "$W/all.tok"; cd "$R" || exit 1
while read -r l; do i=$((i+1)); echo "$l" > "$W/$i.src"; .venv/bin/python lab/c3/cases.py tok "$W/$i.src" && cat "$W/$i.tok" >> "$W/all.tok"; done < "$W/list.txt"
echo "$i starts"; "$D/../slot.sh" lab/c3/moves/target/release/moves lab/c3/work/$N.cases "$W/all.tok" --secs 200 --width 60 --slack 90 > "$D/real/polish-$N.log" 2>&1; grep -E "FOUND|^end" "$D/real/polish-$N.log" | tail -3 | cut -c1-1200
