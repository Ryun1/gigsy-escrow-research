"""clash.py NAME [..]   which rows exclude or change each other: slot by slot, then the changes that save"""
import sys, io, contextlib
sys.argv.append("room=0")
with contextlib.redirect_stdout(io.StringIO()): import solve as S
import collections
E = collections.Counter(); K = collections.Counter(); A = collections.Counter(); good = []; seen = set()
for (a, x, b, y), p in S.pair.items():
    A[a, b] += 1
    if p is None: E[a, b] += 1; continue
    if S.singles[a, x] is None or S.singles[b, y] is None: continue
    d = S.inter(a, x, b, y)
    if abs(d) > .05:
        K[a, b] += 1
        k = (S.label(S.opts[a][x]), S.label(S.opts[b][y]))
        if d < -.05: good.append((d, p[0] - S.singles[a, x][0] - S.singles[b, y][0], p[1] - S.singles[a, x][1] - S.singles[b, y][1], S.J(p), *k))
print(S.name, "| slots | pairs | exclude | change |")
for k in A:
    if E[k] or K[k]: print(f"| {k[0]} x {k[1]} | {A[k]} | {E[k]} | {K[k]} |")
print("cheapest together, among pairs that help each other (bits and run saved by meeting, then the pair's total 5.5 x bits + run):")
for g in sorted(good, key=lambda g: g[3])[:12]: print(f"  {g[1]:+d} {g[2]:+.3f}  total {g[3]:+.3f}  {g[4]} WITH {g[5]}")
