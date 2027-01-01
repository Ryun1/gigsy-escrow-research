"""near.py : near.tsv from lib/*.tsv and out/*.tsv: right programs 1 to 3 bits over a byte whose running cost would win once those bits are gone"""
import sys, glob, math, re
from pathlib import Path
B = Path(__file__).resolve().parent; R = B.parents[3]
BEST = dict(secret=2234, owner=3307, **{"time-lock": 4996, "two-of-three": 5087}, shop=5935, swap=6230, counter=7721, escrow=10289)
def size(b): n = b // 8 + 1; return 44 * (n + (1 if n < 24 else 2 if n < 256 else 3))
wide = {}; rows = []; seen = set()
sys.path[:0] = [str(R / "lab")]
for n in BEST:
    files = [B / f"lib/{n}.tsv", B / f"tok/{n}.tsv"] + [Path(x) for x in glob.glob(str(B / f"out/{n}*.tsv"))]
    t = BEST[n] - 1
    if n == "owner": print("owner: clean target is 3,349, the 3,307 family has the batch gap", file=sys.stderr)
    for f in files:
        if not f.exists(): continue
        for l in f.open():
            w = l.rstrip("\n").split("\t"); price, bits, run, wrong = float(w[0]), int(w[1]), float(w[2]), int(w[3])
            if wrong or w[-1] in seen or "UNSAFE" in w[-2] or "wrong" in w[-2]: continue
            over = (bits + 1) % 8
            for o in ((bits + 1) % 8 or 8, (bits + 1) % 8 + 8):
                if t - size(bits - o) - run >= 0 and o < 12: wide.setdefault(n, []).append((5.5 * bits + run, run, bits, w[-2], w[-1])); break
            for o in (over, over + 8):
                if o == 0 or o > 11 or (o > 3 and o < 8): continue
                room = t - size(bits - o) - run
                if room >= 0: seen.add(w[-1]); rows.append((n, w[-2] if f.parent.name in ("lib", "tok") else f"out/{f.name}:{w[-2][:60]}", bits, o, room, run, w[-1])); break
rows.sort(key=lambda r: (list(BEST).index(r[0]), r[3], -r[4]))
kept = []; cls = {}
for r in rows:
    k = (r[0], r[2], round(r[4], 1)); cls[k] = cls.get(k, 0) + 1
    if cls[k] <= 3: kept.append(r)
with open(B / "near.tsv", "w") as f:
    f.write("contract\tfile\tbits\tbits over\troom in lovelace\trun\tprogram (tok)\n")
    for r in kept: f.write(f"{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\t{r[4]:.2f}\t{r[5]:.3f}\t{r[6]}\n")
for n in wide:
    c = {}; o = []; d = set()
    for sm, run, bits, f, tok in sorted(wide[n]):
        k = (bits, round(run, 1)); c[k] = c.get(k, 0) + 1
        if c[k] <= 2 and tok not in d: d.add(tok); o.append(f"{run}\t{bits}\t{f}\t{tok}\n")
    (B / f"lib/near-{n}.tsv").write_text("".join(o))
from collections import Counter
print(len(rows), "programs,", len(kept), "kept (3 of one size and run)", Counter((r[0], r[3]) for r in kept))
