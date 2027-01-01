#!/bin/bash
# vet.sh NAME BEST LOG..: writes every find priced under BEST to finds/NAME-*.src and runs that contract's extra checks on it: verify.sh for the escrow, batch3.py for two-of-three, batch.py for owner and time-lock. Through slot.sh when there are finds
D="$(cd "$(dirname "$0")" && pwd)"; R="$(cd "$D/../../../.." && pwd)"; N=$1; B=$2; shift 2; L=(); for f in "$@"; do L+=("$(cd "$(dirname "$f")" && pwd)/$(basename "$f")"); done; cd "$R" || exit 1; mkdir -p "$D/finds"
python3 - "$N" "$B" "$D/finds" "${L[@]}" > "$D/finds/$N.list" <<'P'
import re, sys
n, b, d = sys.argv[1], float(sys.argv[2]), sys.argv[3]; seen = set()
for f in sys.argv[4:]:
    for l in open(f):
        m = re.match(r"  (?:BEST|find) ([\d.]+) (\d+) bits.*? s: (.*)", l)
        if m and float(m[1]) < b - 0.004 and m[3] not in seen: seen.add(m[3]); p = f"{d}/{n}-{m[1]}-{len(seen)}.src"; open(p, "w").write(m[3] + "\n"); print(p)
P
echo "$N: $(grep -c . "$D/finds/$N.list") finds under $B"
while read -r f; do lab/c3/moves.sh "$N" "$f" --check | tail -1; .venv/bin/python lab/r2/tohex.py "$f"; h=${f%.src}.hex
  case $N in escrow) sh candidates/y11/verify.sh "$f";; two-of-three) .venv/bin/python candidates/c3/x-398a15/two2/batch3.py "$N" "$h";; owner|time-lock) .venv/bin/python candidates/c3/w-0d26ba-orch/batch.py "$N" "$h";; esac; done < "$D/finds/$N.list"
