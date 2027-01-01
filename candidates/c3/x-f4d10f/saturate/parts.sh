#!/bin/bash
# how many parts of a known program have been searched to the end
cd "$(dirname "$0")"; while read -r c f o; do ./go.sh "o-$f.out" 45 "$c" "in/$f.src" --off eq --facts 300 --helpers 0 --sinks 0 --sink 0 --polish 1 --passes 1.3,2,0.3,1 $o; echo "== $f $o"; grep -E "polish|BEST|way through|panick" "o-$f.out" | cut -c1-140; done <<'L'
owner owner-best --outside
secret secret
escrow escrow-best
escrow escrow-l7
L
