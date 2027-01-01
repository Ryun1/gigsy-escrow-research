#!/bin/bash
# ctl25.sh: the resumable, threaded build against itself on one thread and against a run killed in the middle (kill -9, half a line left behind)
cd "$(dirname "$0")"; X=bin/v25; T=$(mktemp -d); F="--cmin 12 --glue 10 --first 10"
one(){ n=$1; u=$2; shift 2
  a=$($X t/$n.t --under $u --secs 280 --par 1 "$@" | grep '^round'); b=$($X t/$n.t --under $u --secs 280 --par 5 --state $T/$n.b "$@" | grep '^round')
  $X t/$n.t --under $u --secs 280 --par 5 --state $T/$n.c "$@" > /dev/null 2>&1 & p=$!; sleep ${S:-1}; kill -9 $p; wait $p 2>/dev/null; k=$(grep -c '^D' $T/$n.c); printf 'D 12' >> $T/$n.c
  c=$($X t/$n.t --under $u --secs 280 --par 5 --state $T/$n.c "$@"); for r in "$a" "$b" "$(grep '^round' <<<"$c")"; do sed -E 's/, 0 dups, [0-9.]+s, cpu [0-9]+s//; s/( bits) .*/\1/' <<<"$r"; done; echo "  $n: killed after $k parts; $(grep carrying <<<"$c")"; }
S=0.5 one ksy-1-PSR 5036.3 $F --kind n=L,s=x --eager
S=3 one g668-PSE 5002.6 $F
S=1 one ksy-3-PSRH 5000.375 $F --kind n=L,s=x --eager
