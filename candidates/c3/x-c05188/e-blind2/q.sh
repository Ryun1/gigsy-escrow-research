#!/bin/bash
# q.sh NAME..: check.sh and the exact price before rounding, for NAME.src in this folder
cd /Users/xxxx/auto-research/gigsy-escrow-research; E=candidates/c3/x-c05188/e-blind2
for f in "$@"; do bash candidates/c3/tools-b87ff1/check.sh escrow $E/$f.src; .venv/bin/python - $E/$f.src <<'P'
import sys; sys.path.insert(0,'candidates/c3/x-c05188/fractions'); import price
c=price.scored('escrow'); r=price.price(open(sys.argv[1]).read(),c); print('   ',r and (r[0],round(r[1],2),round(r[2],2)))
P
done
