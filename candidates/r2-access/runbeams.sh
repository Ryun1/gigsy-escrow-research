cd /Users/xxxx/auto-research/gigsy-escrow-research
for s in ff rhh-g ctxff via2 ocase dcase pcase rhh lk-lov rh-v; do
  mkdir -p candidates/r2-access/b-$s; cp candidates/r2-access/beam/*.py candidates/r2-access/b-$s/
  WILD=0.1 python3 candidates/r2-access/b-$s/beam.py 200 24 45 candidates/r2-access/seeds/$s.src > candidates/r2-access/b-$s/log 2>&1
done
