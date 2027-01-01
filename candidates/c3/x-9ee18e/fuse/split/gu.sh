#!/bin/bash
# gu.sh SECS SHAPE UNDER [ARGS..]: runs u.sh, keeps the result in logu.txt
cd "$(dirname "$0")"; T=$1 S=$2 U=$3; shift 3; o=$(./u.sh $S $U $T --show 2 "$@" 2>&1 | cut -c1-560); { echo "== $S under $U, $T s, $* ${MAIN:+MAIN=$MAIN }${STEP:+STEP=$STEP }${START:+START=$START }${END:+END=$END }${ROUND:+ROUND=$ROUND}"; echo "$o"; } | tee -a logu.txt
