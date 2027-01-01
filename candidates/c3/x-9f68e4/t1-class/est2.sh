#!/bin/bash
# est2.sh DEEP N SECS ARGS..: m1.sh, a few parts out of N, to see how long the whole takes
D=$1; N=$2; S=$3; shift 3; for i in 1 $((N/3)) $((N*2/3)); do ./m1.sh $S 5086.72 --split $D --part $i/$N "$@" | head -1; done
