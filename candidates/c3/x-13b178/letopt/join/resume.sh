#!/bin/bash
# resume.sh: the rest of joining on the escrow, in slot-sized pieces: numbers 1,050 to 1,499 (plants B and A2 are among them), the three forms the plants pushed out, the random 300, then the count over numbers 0 to 1,049. A piece with a finished log is skipped.
cd "$(dirname "$0")/.." || exit 1; S=../../x-398a15/slot.sh; W=../../../../lab/c3/work/escrow.cases
go() { o=$1; f=$2; i=$3; n=$4; sl=$5; k=$6; [ -e join/$o.done ] && return
  $S perl -e 'alarm shift; exec @ARGV' 420 tool/bin/l5 $W $f --skip $i --take $n --from 2 --k $k --slack $sl --show 1 --dumpn 3 --top 200 --live 10080.3 -v --dump join/$o.tsv > join/$o.log 2>&1; x=$?; [ $x = 0 ] && touch join/$o.done
  echo "$o: exit $x, starts $(grep -c '^== ' join/$o.log), finished $(grep -c '^  [0-9]* cores.*programs made' join/$o.log), with a right form $(awk '/^== /{if(r)c++;r=0}/right true;/{r=1}END{if(r)c++;print c+0}' join/$o.log), best $(cut -f1 join/$o.tsv | sort -n | head -1)"; }
for i in 1050 1200 1350; do go escrow-r$i join/escrow-ok.tok $i 150 40 3; done
go escrow-displaced join/plant/displaced.tok 0 3 40 3
for i in 0 50 100 150 200 250; do go escrow-rnd$i join/escrow-rnd.tok $i 50 100 3; done
for i in 0 150 300 450 600 750 900; do go count-r$i join/escrow-ok.tok $i 150 0 1; done
