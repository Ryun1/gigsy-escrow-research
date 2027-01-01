cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; B=candidates/c3/x-398a15/breed; T=/tmp/breed398; G=$B/crate/bin/breed-ekt; mkdir -p $T
[ -s $T/escrow.in ] || { .venv/bin/python $B/collect.py $T/lib.tsv; awk -F'\t' '$2=="escrow"||$2=="-"' $T/lib.tsv > $T/escrow.in; }
$G grade lab/c3/work/escrow.cases $T/escrow.ok $T/escrow.un --limit 11300 --cap 400 && sort -n $T/escrow.un > $B/lib/escrow.tsv
cd $B; python3 mk.py escrow es-rec.tsv --top 40 --same 1; python3 mk.py escrow es-don.tsv --within 400 --top 150 --same 1; wc -l lib/es-*.tsv
