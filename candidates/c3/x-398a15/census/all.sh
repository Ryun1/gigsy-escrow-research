#!/bin/bash
# all.sh STAMP SECONDS "KEPT LO HI SECS EACH NAME..".. : builds once, then runs each line's sweep directly (this whole script goes through slot.sh); skips logs already complete; stops after SECONDS
cd "$(dirname "$0")"; R=/Users/xxxx/auto-research/gigsy-escrow-research; t0=$SECONDS; out=run/all-$1.txt; lim=$2; shift 2
[ wide/target2/release/refill -nt wide/src/main.rs ] || (cd wide && CARGO_TARGET_DIR=target2 cargo build --release -j 2 >/dev/null 2>&1)
B=wide/target2/release/refill; [ -x $B ] || { echo "no build" >> $out; exit 1; }
for j in "$@"; do set -- $j; k=$1; lo=$2; hi=$3; s=$4; e=$5; shift 5
 for n in "$@"; do g=run/$n-k$k-$lo-$hi.log; grep -q "regions tried" $g 2>/dev/null && ! grep -q "stopped before" $g && continue
  left=$((lim - SECONDS + t0)); [ $left -gt 15 ] || { echo "time is up before $n k$k" >> $out; exit 0; }; [ $e -lt $left ] || e=$left
  [ run/$n.tok -nt run/$n.src ] || $R/.venv/bin/python $R/lab/c3/cases.py tok run/$n.src; sk=$(grep -o "stopped before region [0-9]*" $g 2>/dev/null | tail -1 | grep -o "[0-9]*$")
  $B $R/lab/c3/work/${n%%.*}.cases run/$n.tok --sharp run/$n.sharp --wide --kept $k --lo $lo --hi $hi --secs $s --total $e --skip ${sk:-0} >> $g 2>&1
  echo "$n k$k $lo-$hi: $(grep -c COMPLETE $g) of $(grep -c '^#' $g) complete; $(tail -1 $g | cut -c1-80) $(grep -E 'FOUND' $g | sort -k2n | head -1 | cut -c1-40)" >> $out; done; done
