#!/bin/bash
# run.sh TOOL SECS START..: moves (restructure) or size (bits against steps) from each start, results in out/. Lines "TOOL START" in skip.txt are left out.
cd /Users/xxxx/auto-research/gigsy-escrow-research; T=candidates/c3/x-13b178/thread; mkdir -p $T/out; tool=$1; s=$2; shift 2
for b in "$@"; do grep -qx "$tool $b" $T/skip.txt && continue; n=${b%-*-*}; f=$T/starts/$b.src
  if [ $tool = moves ]; then lab/c3/moves.sh $n $f $s 40 > $T/out/moves-$b.out 2>&1; else candidates/c3/tools-b87ff1/size.sh $s $n $f --slack 130 --keep 20 > $T/out/size-$b.out 2>&1; fi
  echo "$tool $b: $(grep -oE 'FOUND [0-9.]+ [0-9]+ bits' $T/out/$tool-$b.out | sort -k2n | head -1) $(tail -1 $T/out/$tool-$b.out | cut -c1-160)"
done
