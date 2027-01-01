"""survivor.py: the one surviving one-node mutant that isn't the same program: the payment's own constructor taken from the redeemer's tag, the datum's still from the winner's kind.
mutants.py samples 3,000 contexts a family; this runs it on all of the leftover-payment family and on the exact transaction."""
import sys
sys.argv = sys.argv[:1]
from attack import *
src = TARGET.read_text(); A = "[#constrData kt [#mkCons w"; B2 = "[#constrData kt ex]"; assert src.count(A) == src.count(B2) == 1
outer, inner = program(src.replace(A, "[#constrData tag [#mkCons w")), program(src.replace(B2, "[#constrData tag ex]")); ref_, tg = engine.Program(REF), program(src)
W = addr(scr(S)); H32 = B(h(1) + b"1234"); c = ctx(C(0, W, H32), outs=[out(W, V0, C(1, H32))])
yes = lambda p, c: ans(p, c) not in (None, -1)
print("award to a script, its payment carrying a datum hash that the redeemer repeats: theirs", yes(ref_, c), "target", yes(tg, c), "outer mutant", yes(outer, c), "inner mutant", yes(inner, c))
n = [0, 0, 0, 0]
for fa, c, poss in cases():
    if fa not in ("leftover payment", "redeemer", "award") or not poss: continue
    w = yes(ref_, c); n[0] += 1
    for i, p in enumerate((tg, outer, inner)): n[i + 1] += yes(p, c) != w
print("contexts", n[0], "differences: target", n[1], "outer mutant", n[2], "inner mutant", n[3])
