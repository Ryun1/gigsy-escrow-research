#!/bin/bash
# size.sh SPLIT N 'START' ARGS..: how many choices a whole search would take, guessed from 12 random parts out of N
cd "$(dirname "$0")/core"; d=$1; n=$2; shift 2; base=$(./target/release/core2 "$@" --split "$d" --part "$n/$n" --secs 9 | awk '{print $1; exit}')
for i in $(seq 12); do nice -n 10 ./target/release/core2 "$@" --split "$d" --part "$((RANDOM * 32768 % n + RANDOM % n))/$n" --secs 2 | head -1; done | awk -v b="$base" -v n="$n" '/CUT/{c++} {s+=$1-b} END{printf "prefix %d, whole about %.3g choices (%d of 12 cut off)\n", b, b+s/12*n, c}'
