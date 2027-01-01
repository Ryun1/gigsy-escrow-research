#!/bin/bash
# control.sh: the known programs loopdp must find again (or beat). Run after every change to loopdp.
cd "$(dirname "$0")/loopdp" || exit 1
while read -r want args; do got=$(./run.sh 60 $args --show 1 2>/dev/null | grep -oE '^[0-9]+\.[0-9]+ [0-9]+ bits' | head -1); awk -v g="${got:-99999}" -v w="$want" -v a="$args" 'BEGIN { print (g + 0 <= w + 0.011 ? "ok    " : "BROKEN"), g, "wanted", w, "|", a }'; done <<'L'
5934.68 shop --beat 5935 --bodies 0 --openers 2
6229.18 swap --beat 6229.2 --bodies 0 --openers 2
6009.84 shop --beat 5967 --bodies 0 --openers 2 --forma
6293.95 swap --beat 6294 --bodies 0 --openers 2 --forma
L
