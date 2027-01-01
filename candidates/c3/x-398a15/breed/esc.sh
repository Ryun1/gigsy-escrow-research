cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; B=candidates/c3/x-398a15/breed; T=/tmp/breed398; mkdir -p $T; G=$B/crate/bin/breed-ekt
.venv/bin/python $B/collect.py $T/lib.tsv; awk -F'\t' '$2=="escrow"||$2=="-"' $T/lib.tsv > $T/escrow.in; awk -F'\t' '$2!="escrow"' $T/lib.tsv > $T/small.in
$G grade lab/c3/work/escrow.cases $T/escrow.in $T/escrow.un --limit 11300 --cap 400; sort -n $T/escrow.un > $B/lib/escrow.tsv
for n in owner time-lock two-of-three shop swap counter; do $G grade lab/c3/work/$n.cases $T/small.in $T/$n.un --limit 12000 --cap 400; sort -n $T/$n.un > $B/lib/$n.tsv; done
cd $B; python3 mk.py escrow es-rec.tsv --top 40 --same 1; python3 mk.py escrow es-don.tsv --within 400 --top 150 --same 1
for x in shop:sh swap:sw two-of-three:tt time-lock:tl owner:ow; do n=${x%:*}; p=${x#*:}; python3 mk.py $n $p-rec.tsv --top 40; python3 mk.py $n $p-don.tsv --within 600 --top 130; done
python3 mk.py counter ct-rec.tsv --extra tok/counter.tsv --top 45; python3 mk.py counter ct-don.tsv --extra tok/counter.tsv --within 700 --top 120
python3 near.py
(head -6 lib/ct-rec.tsv; grep -E 'ch-(u0|t1|t0|u4|u5|s1|k1)\.tok|r7734\.tok|r967\.tok|2223\.tok|count-two/(k2|c2|q2|u3)\.src' lib/ct-don.tsv) | awk '!s[$0]++' > lib/ct-front.tsv; wc -l lib/ct-front.tsv
