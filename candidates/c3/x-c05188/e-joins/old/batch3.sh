#!/bin/bash
# batch3.sh: right ones up to 10,260 and wrong ones under 10,130 (few holes), narrower sets
cd "$(dirname "$0")"; export JO=20 CO=80; L="#lessThanInteger"; M="$L nil closed unit"
CLASS=3 ON="$L" ./r2.sh n-both 150
NAMED=1 CLASS=3 ON="$L" ./r2.sh n-named 150
NAMED=1 PICK=1 CLASS=3 ON="$L" ./r2.sh n-named-pick 150
HOLES=6 CLASS=3 ON="$L" ./r2.sh h-both 150
HOLES=6 NAMED=1 PICK=1 CLASS=3 ON="$L" ./r2.sh h-named-pick 150
HOLES=6 CLASS=16 ON="$L" OFF="#ifThenElse" ./r2.sh h-left-list 150
CLASS=15 ON="$M" ./r2.sh n-lists 170
