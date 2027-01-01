#!/bin/bash
# group2.sh NAME: the stopped runs in smaller parts, for the slot (queue2.sh)
cd "$(dirname "$0")"; L="#lessThanInteger"; r(){ env JO=20 CO=80 LIM=10173.7 "$@"; }
case $1 in
s1) for p in o d l w; do r CLASS=3 ON="$L$([ $p = w ] && echo ' bnd')" SLOTS="$p" ./run.sh s-slot-$p 60; done;;
s2) r CLASS=3 ON="$L nil #constrData" ./run.sh s-constrdata 110; r CLASS=3 ON="$L bnd red" ./run.sh s-bnd-red 110; r CLASS=3 ON="$L" ETA=1 ./run.sh s-eta 110;;
s3) r CLASS=3 ON="$L" SLOTS=d ./run.sh s-slot-d2 90; r CLASS=1 TWO=1 JO=20 ./run.sh s-two-false 110; r CLASS=2 ON="$L" OFF="#lessThanEqualsInteger" TWO=1 ./run.sh s-two-true 110; r CLASS=8 ON="$L" OFF="#dropList #nullList" ./run.sh s-unit 110;;
esac
