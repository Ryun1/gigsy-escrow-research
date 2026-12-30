cd /Users/xxxx/auto-research/gigsy-escrow-research
a=""; for n in "$@"; do python3 candidates/z2/build.py candidates/z2/$n.t || exit 1; a="$a candidates/z2/$n.src"; done
candidates/y0/run.sh price $a | tail -n +2
for f in $a; do
  if grep -v '^;' $f | grep -qE '\(constr |letc|ifThenElse' || grep -v '^;' $f | grep -oE '\(data [0-9a-f]+\)' | grep -qv 82d87980d87a80; then echo "$f: outside the fast checker's limits, UNCHECKED: use run.sh check"; continue; fi
  r=$(bash candidates/x0/fast/fast.sh $f 2>&1); echo "$r" | grep -q 'wrong' && echo "$r" | sed "s|^|$(basename $f) |" || echo "$f UNCHECKED: $r"
done
