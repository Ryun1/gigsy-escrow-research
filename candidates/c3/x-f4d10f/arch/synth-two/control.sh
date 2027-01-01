#!/bin/bash
# control.sh: the known programs loopdp must find again (or beat), one line each. Run after every change to loopdp.
cd "$(dirname "$0")/loopdp" || exit 1
while read -r want args; do got=$(./run.sh 60 $args --show 1 2>/dev/null | grep -oE '^[0-9]+\.[0-9]+ [0-9]+ bits' | head -1); awk -v g="${got:-99999}" -v w="$want" -v a="$args" 'BEGIN { print (g + 0 <= w + 0.011 ? "ok    " : "BROKEN"), g, "wanted", w, "|", a }'; done <<'L'
3306.51 owner --beat 3307
3349.59 owner --beat 3349.6 --miss 3252,1980467
3397.11 owner --beat 3400 --bodies 2
3474.91 owner --beat 3480 --bodies 0 --openers 2
5349.22 time-lock --beat 5360
4995.64 time-lock --beat 4995.7 --bodies 2
5028.60 time-lock --beat 5029 --bodies 0 --openers 2
L
