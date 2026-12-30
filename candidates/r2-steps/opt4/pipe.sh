B=./t3/release/superopt
export TS=10944.6 TA=11038.1
for n in P8 P9 P2; do OB=56 $B nb plant/$n.tok 2 0 plant > t.out 2>t.err; echo "$n: $(grep -c . t.out) found; $(cut -d'|' -f1 t.out | head -1) $(tail -1 t.err)" >> ptest3.log; done
unset TS TA
for f in snap5 ft; do OB=200 $B nb $f.tok 2 0 wide > wide-$f.out 2> wide-$f.log; done
OB=56 $B nb two.tok 2 -5 weak5 > weak5.out 2> weak5.log
STOP=1798518000 sh run.sh
