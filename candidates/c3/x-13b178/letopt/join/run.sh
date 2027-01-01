#!/bin/bash
# join, screen (right, one of each written-out form), share. Pieces of about 5 minutes.
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work; P=../../../../.venv/bin/python; L=tool/bin/l5
one() { n=$1; in=$2; cap=$3; live=$4; step=$5; max=$6
  $S $P join/join.py $in join/$n.tok; $S $L $W/$n.cases join/$n.tok --screen $cap join/$n-ok.tsv
  $P totok.py join/$n-ok.tsv; k=$(wc -l < join/$n-ok.tok); echo "$n: $k right different forms"
  for ((i=0; i<k && i<max; i+=step)); do $S perl -e 'alarm shift; exec @ARGV' 420 $L $W/$n.cases join/$n-ok.tok --skip $i --take $step --from 2 --k 3 --slack 40 --show 1 --dumpn 3 --top 200 --live $live --dump join/$n-r$i.tsv > join/$n-r$i.log 2>&1; echo "$n $i: exit $?, starts $(grep -c '^== ' join/$n-r$i.log), finished $(grep -c '^  [0-9]* cores.*programs made' join/$n-r$i.log), best $(cut -f1 join/$n-r$i.tsv | sort -n | head -1)"; done; }
one two-of-three join/two-in.tsv 9500 4906.9 400 2400
one escrow join/escrow-in.tsv 15000 10080.3 150 1500
