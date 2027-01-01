#!/bin/bash
# g4.sh: sizes of G shapes (limit on), under 5,000.00 and under our best
export X=core/p14; for u in 5000.005 5086.705; do for n in GS-sxny-h10-hit GS-sxnym-h10-miss GS-sxnym-h10-hit GK-sxny-h01-miss; do echo "$n $u $(./run.sh nG2.txt $n --par 8 --aref 4 --one --flat --under $u --smem 6700 --lets 2 --secs 6 | cut -c1-300)"; done; done
