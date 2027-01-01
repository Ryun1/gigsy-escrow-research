#!/bin/bash
# tie.sh SECS TAG NAME=FILE ..   tied change then any change
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; s=$1; g=$2; shift 2
for x in "$@"; do n=${x%%=*}; f=${x#*=}; candidates/c3/x-13b178/bench/t.sh $n candidates/c3/$f $g-$(basename $f .src) --secs $s --show 8; done
