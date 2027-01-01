#!/bin/bash
# go.sh SECS SHAPE UNDER [ARGS..]: all three pieces open; one line of result, kept in log.txt with the options
cd "$(dirname "$0")"; T=$1 S=$2 U=$3; shift 3; o=$(./run.sh $S $U $T --show 2 "$@" | cut -c1-520); { echo "== $S under $U, $T s, ${*:-as run.sh} ${STEP:+STEP=$STEP }${START:+START=$START }${END:+END=$END}"; echo "$o"; } | tee -a log.txt
