#!/bin/bash
# share every program of two/all.tok again (own names may stay, up to 3 new), in pieces of 300; then the cheapest 200 with up to 4
S=../../x-398a15/slot.sh; W=../../../../lab/c3/work/two-of-three.cases; n=$(wc -l < two/all.tok)
go() { o=$1; shift; $S perl -e 'alarm shift; exec @ARGV' 400 tool/bin/l5 $W two/all.tok "$@" --from 2 --slack 40 --show 1 --dumpn 5 --live 4906.9 -v --dump two/$o.tsv > two/$o.log 2>&1; echo "$o: exit $?, starts $(grep -c '^== ' two/$o.log), finished $(grep -c '^  [0-9]* cores.*programs made' two/$o.log), no right core $(awk '/^== /{if(h&&!k)b++; h=1; k=0} /right true;/{k=1} END{if(!k)b++; print b+0}' two/$o.log), best $(cut -f1 two/$o.tsv | sort -n | head -1)"; }
for ((i=0; i<n; i+=300)); do go k3-$i --skip $i --take 300 --k 3 --top 200; done
go k4-0 --skip 0 --take 200 --k 4 --top 200
