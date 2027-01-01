#!/bin/bash
# walk.sh SECS SLACK TAG NAME=FILE ..   the pool walk
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; s=$1; k=$2; g=$3; shift 3
for x in "$@"; do n=${x%%=*}; f=${x#*=}; candidates/c3/x-13b178/bench/f.sh $n candidates/c3/$f walk$g-$(basename $f .src) --secs $s --slack $k; done
