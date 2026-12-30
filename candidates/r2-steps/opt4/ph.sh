B=./t3/release/superopt; Q=$(pgrep -f "t3/release/superopt nb s/"); kill -STOP $Q
export OB=56
for n in p3 p5; do $B nb plant/$n.tok 2 0.5 pair$n > plant/$n.s1 2>t.err; echo "$n stage 1: $(grep -c . plant/$n.s1) exact, cheapest: $(sort -n plant/$n.s1 | head -4 | cut -d' ' -f1-3 | tr '\n' ';') $(tail -1 t.err)"
F=$(sort -n plant/$n.s1 | head -1 | awk '{print $8}'); (cd ../../..; .venv/bin/python candidates/r2-cross/opt/seeds.py candidates/r2-steps/opt4/plant/s2.tok candidates/r2-steps/opt4/found/pair$n/$F.src)
$B nb plant/s2.tok 2 0.5 pair$n > plant/$n.s2 2>t.err; echo "$n stage 2: $(grep -c . plant/$n.s2) exact, cheapest $(sort -n plant/$n.s2 | head -3 | cut -d' ' -f1-3 | tr '\n' ';') $(tail -1 t.err)"; done
kill -CONT $Q; echo end
