#!/bin/bash
# polish.sh NAME FILE.src [ROUNDS]: a new escrow layout as far down as it goes: size search, then every part of 8 to 60 bits replaced, again from the best. Best program in two/pol-NAME.src
cd /Users/xxxx/auto-research/gigsy-escrow-research; E=candidates/c3; R=$E/coord-f46f26/repair; W=$R/two; n=$1; grep -v '^[#;]' $2 | tr '\n' ' ' > $W/pol-$n.src; best=99999
for i in $(seq ${3:-3}); do
  .venv/bin/python lab/c3/cases.py tok $W/pol-$n.src > /dev/null || exit 1
  nice $E/coord-f46f26/relax/size/target/release/moves lab/c3/work/escrow.cases $W/pol-$n.tok --pareto --secs 25 --slack 80 --keep 60 --dump $W/sz-pol-$n-$i.tsv > $W/sz-pol-$n.log 2>&1
  l=$(sort -n $W/sz-pol-$n-$i.tsv | head -1); a=$(cut -f1,2 <<<"$l" | tr '\t' ' '); awk -F'\t' '{print $NF}' <<<"$l" > $W/pol-$n.src
  d=$($R/parts2.sh escrow $W/pol-$n.src pol-$n-$i --below ${a%% *} --lo 8 --hi 60 --secs 3 --total 30 | head -1 | cut -d: -f1)
  f=$(grep -h FOUND $d/out | sort -k2n | head -1); p=$(awk '{print $2,$3}' <<<"$f"); [ -n "$f" ] && sed 's/.*bits: //' <<<"$f" > $W/pol-$n.src
  echo "$n round $i: size search $a, parts ${p:-nothing} ($(tail -1 $d/out | cut -c1-44))"; [ -z "$f" ] && break
done
