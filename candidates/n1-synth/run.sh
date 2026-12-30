#!/bin/zsh
# run.sh SECS MAX job... : one after the other, appended to log.txt
cd ${0:h}; s=$1; m=$2; shift 2
for j in $@; do target3/release/synth jobs/$j $m secs=$s >> log.txt 2>&1; done
