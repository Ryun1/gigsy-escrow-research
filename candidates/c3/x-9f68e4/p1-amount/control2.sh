#!/bin/bash
# control2.sh: the known programs loopdp2 must find again, old ones and the leftover join (shop-h5-false 5934.79, swap-h5-false 6273.28)
cd "$(dirname "$0")/loopdp2" || exit 1
while read -r want args; do o=$(./run.sh 60 $args --show 1 2>/dev/null); got=$(grep -oE '^[0-9]+\.[0-9]+ [0-9]+ bits' <<<"$o" | head -1); awk -v g="${got:-99999}" -v w="$want" -v a="$args" 'BEGIN { print (g + 0 <= w + 0.011 && g + 0 >= w - 0.011 ? "ok    " : "DIFFERS"), g, "wanted", w, "|", a }'; grep -E '^[0-9]+\.[0-9]+ [0-9]+ bits' <<<"$o" | head -1 | sed 's/^/   /'; done <<'L'
5934.68 shop --beat 5935 --bodies 0 --openers 2 --pair
6229.18 swap --beat 6229.2 --bodies 0 --openers 2 --pair
6009.84 shop --beat 5967 --bodies 0 --openers 2 --forma --pair
6293.95 swap --beat 6294 --bodies 0 --openers 2 --forma --pair
5934.79 shop --beat 5935 --bodies 0 --openers 2 --left
6273.28 swap --beat 6273.4 --bodies 0 --openers 2 --left
5965.95 shop --beat 5967 --bodies 0 --openers 2 --forma --left
L
