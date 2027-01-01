"""under.py BEST LOG..: finds priced under BEST, and the cheapest three at any price"""
import re, sys
best = float(sys.argv[1])
for f in sys.argv[2:]:
    L = open(f).read().split("\n"); r = [(float(m[1]), int(m[2]), i) for i, l in enumerate(L) if (m := re.match(r"  (?:BEST|find) ([\d.]+) (\d+) bits", l))]
    r.sort(); u = [x for x in r if x[0] < best - 0.004]; print(f, "|", L[-2][:170] if len(L) > 1 else "empty"); print("   UNDER:" if u else "   nothing under", best, "| cheapest", [x[:2] for x in r[:3]])
    for x in u[:3]: print("\n".join(L[x[2]:x[2] + 3]))
