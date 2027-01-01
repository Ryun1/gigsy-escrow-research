"""canon.py IN.tsv OUT.tsv MAXPRICE: one program for each set that differs only in the order of an #equalsData's two sides"""
import sys; from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0] = [str(R / "lab/c3"), str(R / "lab")]; sys.setrecursionlimit(10000); import cases, uplc
def rd(t, i, d):
    x = t[i]
    if x == "a": f, i = rd(t, i + 1, d); a, i = rd(t, i, d); return (("a", f, a) if not (f[0] == "a" and f[1] == ("b", "equalsData")) else ("a", ("a", f[1], min(f[2], a, key=repr)), max(f[2], a, key=repr))), i
    if x == "l": b, i = rd(t, i + 1, d); return ("l", b), i
    if x == "c":
        n = int(t[i + 1]); s, i = rd(t, i + 2, d); o = [s]
        for _ in range(n): b, i = rd(t, i, d); o.append(b)
        return ("c", *o), i
    if x == "s":
        g, n = t[i + 1], int(t[i + 2]); i += 3; o = []
        for _ in range(n): b, i = rd(t, i, d); o.append(b)
        return ("s", g, *o), i
    if x in ("v", "b", "ki", "ky", "kd"): return (x, t[i + 1]), i + 2
    return (x,), i + 1
S = {}; n = 0
for l in open(sys.argv[1]):
    p, b, *_, s = l.rstrip("\n").split("\t"); n += 1
    if float(p) < float(sys.argv[3]): S.setdefault(repr(rd(cases.tok(uplc.parse(s)).split(), 0, 0)[0]), l)
open(sys.argv[2], "w").write("".join(S.values())); print(n, "->", len(S))
