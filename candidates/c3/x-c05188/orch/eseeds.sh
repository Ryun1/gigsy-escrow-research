#!/bin/bash
# eseeds.sh: size-against-steps searches from the escrow's exact ties and near rows, through the shared slot, one short job each
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3; X=$PWD/x-c05188; Y=$PWD/x-9ee18e
for f in $X/e-wo/left.src $X/e-wo/selflast.src $Y/ownvalue/f1.src $Y/proofs/n9.src; do echo "## $(date -u +%H:%M) $(basename $f)"; x-398a15/slot.sh tools-b87ff1/size.sh 90 escrow $f --slack 130 --keep 25; done; echo DONE
