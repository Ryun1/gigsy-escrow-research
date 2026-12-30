export TS=10944.6 TA=11038.1 OB=56; B=./t2/release/superopt
for n in P1 P2 P3 P4 P5 P6 P7; do $B nb plant/$n.tok 2 0 plant > t.out 2>t.err; echo "$n: $(grep -c . t.out) found; $(cut -d'|' -f1 t.out | head -1) $(cut -d'|' -f2 t.out | head -1|cut -c1-130) $(tail -1 t.err)"; done
for n in P1+P3 P2+P4 P5+P6 P3+P7; do $B nb plant/$n.tok 2 0.5 pair > plant/$n.s1 2>t.err
echo "$n stage 1: $(grep -c . plant/$n.s1) exact, cheapest: $(sort -n plant/$n.s1 | head -3 | cut -d' ' -f1-3 | tr '\n' ';') $(tail -1 t.err)"
F=$(sort -n plant/$n.s1 | head -1 | awk '{print $8}'); (cd ../../..; .venv/bin/python candidates/r2-cross/opt/seeds.py candidates/r2-steps/opt4/plant/s2.tok candidates/r2-steps/opt4/found/pair/$F.src)
$B nb plant/s2.tok 2 0 plant > t.out 2>t.err; echo "$n stage 2: $(grep -c . t.out) found; $(cut -d'|' -f1 t.out | head -1) $(tail -1 t.err)"; done
echo end
