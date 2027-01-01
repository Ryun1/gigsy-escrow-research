"""table.py LOG..: from the --table blocks: for every change in bits, the cheapest change in run seen, on how many programs, and by what"""
import sys, re
T = {}
for f in sys.argv[1:]:
    c = f.split("cb-")[-1].split(".")[0]
    for l in open(f):
        m = re.match(r"   ([+-]\d+) \(mod 4: (\d)\) ([+-][\d.]+) \[(.*)\]", l)
        if m:
            d, r, k = int(m[1]), float(m[3]), re.split(r"[@\]]", m[4])[0]
            e = T.setdefault(d, []); e.append((r, c, k))
print("bits | mod 4 | cheapest run | lovelace with the bits | programs | by")
for d in sorted(T):
    e = sorted(T[d]); print(f"{d:+} | {d % 4} | {e[0][0]:+.2f} | {e[0][0] + 5.5 * d:+.1f} | {len(e)} | {', '.join(sorted({x[1] + ':' + x[2] for x in e[:6]}))}")
