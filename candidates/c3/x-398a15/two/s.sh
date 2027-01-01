#!/bin/bash
# s.sh NAME SECS 'START' OPTIONS..: one search with my core2, always through slot.sh; the answer goes to log/NAME.txt
cd "$(dirname "$0")"; mkdir -p log; n=$1; t=$2; s=$3; shift 3; { echo "$s $*"; ../slot.sh core/target/release/core2 "$s" --secs "$t" --nodyn --nosort --show 8 "$@"; } > log/$n.txt 2>&1; echo "== $n"; cut -c1-330 log/$n.txt | tail -n +2 | head -3
