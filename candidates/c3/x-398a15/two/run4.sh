#!/bin/bash
# run4.sh: moves.sh (whole-program restructuring) from my own layouts, 150 s each, one at a time through slot.sh
cd "$(dirname "$0")"
for f in j-once h-test j-dummy j-next o-inl maj-rest; do [ -s log/moves-$f.txt ] && continue; ../slot.sh ../../../../lab/c3/moves.sh two-of-three $f.src 150 > log/moves-$f.tmp 2>&1; { grep FOUND log/moves-$f.tmp | tail -3; tail -2 log/moves-$f.tmp; } > log/moves-$f.txt; done
