#!/bin/bash
# the move search on the starts nobody has run it on, one slot at a time
cd /Users/xxxx/auto-research/gigsy-escrow-research; E=candidates/c3/x-c05188/e-three; X=candidates/c3/x-c05188
for f in e-tag/two-a e-tag/two-b e-tag/two-t e-pairs/d6b-n; do candidates/c3/x-398a15/slot.sh lab/c3/moves.sh escrow $X/$f.src 55 90 > $E/m-$(basename $f).txt 2>&1; done
echo done > $E/m-end.txt
