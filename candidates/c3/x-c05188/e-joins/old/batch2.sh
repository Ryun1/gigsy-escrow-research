#!/bin/bash
# batch2.sh: only what would win (LIM under the live price), many parts at once
cd "$(dirname "$0")"; export JO=20 CO=80 LIM=10173.7; L="#lessThanInteger"; M="$L nil closed unit"
CLASS=15 ON="$M" ./r2.sh w-lists 150
NAMED=1 CLASS=15 ON="$M" ./r2.sh w-named 150
NAMED=1 PICK=1 CLASS=15 ON="$M" ./r2.sh w-named-pick 150
CLASS=15 ON="$L nil #constrData bnd red" SLOTS="o d l w" ./r2.sh w-slots 150
CLASS=3 ON="$L nil" TWO=1 ETA=1 ./r2.sh w-two 150
CLASS=3 ON="$L" HL=1 ./r2.sh w-hl 150
CLASS=3 ON="$L" TEST=1 ./r2.sh w-test 150
CLASS=16 ON="$L" OFF="#ifThenElse" ./r2.sh w-left-list 150
CLASS=16 ON="$L" OFF="#chooseList" ./r2.sh w-left-ite 150
CLASS=15 ON="$M" BIG=1 WRAP=1 ./r2.sh w-constr 150
CLASS=3 ON="$L" RAWST=1 ./r2.sh w-start 150
CLASS=3 ON="$L #equalsByteString #unBData" ./r2.sh w-bytes 150
