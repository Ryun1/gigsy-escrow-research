#!/bin/bash
# group.sh NAME: the runs of one ticket, two to four minutes
cd "$(dirname "$0")"; L="#lessThanInteger"; W="LIM=10173.7"; r(){ env JO=${JO:-20} CO=${CO:-80} "$@"; }
case $1 in
w1) r LIM=10173.7 CLASS=7 ON="$L nil closed unit" ./run.sh w-lists 120; r LIM=10173.7 CLASS=8 ON="$L" ./run.sh w-unit 120; r LIM=10173.7 NAMED=1 PICK=1 CLASS=7 ON="$L nil closed" ./run.sh w-named-pick 120;;
w2) r LIM=10173.7 CLASS=3 ON="$L nil #constrData bnd red" SLOTS="o d l w" ./run.sh w-slots 120; r LIM=10173.7 CLASS=3 ON="$L nil" TWO=1 ETA=1 ./run.sh w-two 120;;
w3) r LIM=10173.7 CLASS=3 ON="$L" HL=1 ./run.sh w-hl 120; r LIM=10173.7 CLASS=3 ON="$L" TEST=1 ./run.sh w-test 120; r LIM=10173.7 NAMED=1 CLASS=7 ON="$L nil closed" ./run.sh w-named 120;;
w4) r LIM=10173.7 CLASS=16 ON="$L" OFF="#ifThenElse" ./run.sh w-left-list 120; r LIM=10173.7 CLASS=16 ON="$L" OFF="#chooseList" ./run.sh w-left-ite 120;;
w5) r LIM=10173.7 CLASS=3 ON="$L" RAWST=1 ./run.sh w-start 120; r LIM=10173.7 CLASS=3 ON="$L #equalsByteString #unBData" ./run.sh w-bytes 120;;
n1) r CLASS=3 ON="$L" ./run.sh n-both 120; r NAMED=1 PICK=1 CLASS=3 ON="$L" ./run.sh n-named-pick 120;;
h1) r HOLES=6 CLASS=3 ON="$L" ./run.sh h-both 120; r HOLES=6 NAMED=1 PICK=1 CLASS=3 ON="$L" ./run.sh h-named-pick 120; r HOLES=6 CLASS=16 ON="$L" OFF="#ifThenElse" ./run.sh h-left-list 120;;
esac
