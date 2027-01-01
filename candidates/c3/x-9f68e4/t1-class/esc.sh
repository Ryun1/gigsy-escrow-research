#!/bin/bash
# esc.sh LIST TAG ARGS..: LIST with 20 s a shape, then the ones cut off with 60 s, then with 240 s. Logs TAG-20.log, TAG-60.log, TAG-240.log. Resumable
cd "$(dirname "$0")"; L=$1; T=$2; shift 2
for s in 20 60 240; do ./sweep3.sh $L $T-$s.log $s "$@" || exit; [ $s = 240 ] && break
  n=$T-$s.cut; grep CUT $T-$s.log | cut -d' ' -f2 > $n.names; grep -wFf $n.names $L > $n; [ -s $n ] || break; L=$n; done
