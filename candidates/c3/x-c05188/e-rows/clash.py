"""clash.py: from the present best, the pairs of rows that help or hurt each other most, and those that exclude each other"""
import io, contextlib, sys, collections
sys.argv += ["room=0", "name=tmp", "cut=120"]
with contextlib.redirect_stdout(io.StringIO()): import solve as S
from solve import *
L = []; ex = collections.Counter()
for (a, x, b, y), w in W.items():
    if x and y and names.index(a) < names.index(b):
        p, q = label(opts[a][x]), label(opts[b][y])
        if w >= INF / 2: ex[a, b] += 1
        else: L.append((w, p, q))
L.sort(); print("sum of the best help for each pair of parts", round(tail[0], 1))
print("help"); [print(f"{w:9.3f}  {p}  +  {q}") for w, p, q in L[:25]]
print("hurt"); [print(f"{w:9.3f}  {p}  +  {q}") for w, p, q in L[-12:]]
print("exclude", dict(ex)); print("pairs", len(L), "of which add up exactly", sum(abs(w) < .001 for w, *_ in L))
