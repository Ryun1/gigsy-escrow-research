"""mk.py NAME OUT [--before UNIXTIME] [--top N] [--within LOVELACE] [--extra FILE]..: a list for breed from lib/NAME.tsv: right ones, by bits x 5.5 + run, at most 2 of one size and run"""
import sys
from pathlib import Path
B = Path(__file__).resolve().parent; a = sys.argv[1:]; o = lambda k, d: type(d)(a[a.index(k) + 1]) if k in a else d
rows = []
for f in [B / f"lib/{a[0]}.tsv"] + [Path(a[i + 1]) for i, x in enumerate(a) if x == "--extra"]:
    if f.exists(): rows += [l.rstrip("\n").split("\t") for l in f.open()]
rows = [r for r in rows if r[3] == "0" and "UNSAFE" not in r[7] and "wrong" not in r[7] and int(r[5]) < o("--before", 9999999999)]
for r in rows: r.append(5.5 * int(r[1]) + float(r[2]))
rows.sort(key=lambda r: r[-1]); m = rows[0][-1]; c = {}; seen = set(); out = []
for r in rows:
    k = (r[1], round(float(r[2]), 1)); c[k] = c.get(k, 0) + 1
    if c[k] > o("--same", 2) or r[8] in seen or r[-1] > m + o("--within", 1e9): continue
    seen.add(r[8]); out.append("\t".join(r[:-1]))
out = out[:o("--top", 100000)]; Path(B / "lib" / a[1]).write_text("\n".join(out) + "\n"); print(a[1], len(out), "programs, cheapest", min(float(x.split("\t")[0]) for x in out))
