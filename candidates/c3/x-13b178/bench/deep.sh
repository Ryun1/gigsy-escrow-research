#!/bin/bash
# deep.sh SECS NAME=FILE ..   every pair of single or tied changes, then a third change on the 300 best near misses
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; s=$1; shift
for x in "$@"; do n=${x%%=*}; f=${x#*=}; candidates/c3/x-13b178/bench/t.sh $n candidates/c3/$f deep-$(basename $f .src) --single --third 300 --slack 12 --show 12 --secs $s; done
