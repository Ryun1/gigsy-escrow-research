"""more.py: a refund with no start time as a mutant, and whole transactions with several locks of this contract at once, judged as the ledger does (every lock's run must pass, totals within the limits)."""
import sys
sys.argv = sys.argv[:1]
from attack import *
src = TARGET.read_text(); a = "(case [#unConstrData bnd] (\\ _ #headList))"; assert src.count(a) == 1
m = program(src.replace(a, "(case [#unConstrData bnd] (\\ k f (case f (\\ a b a) [#iData 99999999999999999999]))))")[:]) if False else None
ps = [engine.Program(REF), program(TARGET.read_text())]
nost = program(src.replace(a, "(case [#unConstrData bnd] (\\ k f (case f (\\ a b a) [#iData 99999999999999999999])))"))
K = [ctx(C(1), r=rng(None, x), signers=s) for x in (None, T + 5, T - 5, 0) for s in ((P,), (P, Q), (h(1), P))]
print("mutant 'refund with no start time': opens", sum(ans(nost, c) not in (None, -1) for c in K), "of", len(K), "; theirs", sum(ans(ps[0], c) is not None for c in K), "; target", sum(ans(ps[1], c) is not None for c in K))
rnd.seed(SEED + 5); n = ok = bad = 0; rel = 0; shapes = collections.Counter(); Wq = addr(key(Q), stakes[1])
MEMMAX, CPUMAX = 16_500_000, 10**10
def tx_runs(locks, reds, outs, sg, r, fillers):
    ins = sorted([(rf, out(addr(scr(OWN), st), v, C(2, d))) for rf, st, v, d in locks] + fillers, key=lambda x: x[0]); mp = [(C(1, ref(*rf)), rd) for rf, rd in sorted(zip([l[0] for l in locks], reds))]
    for (rf, st, v, d), rd in zip(locks, reds):
        c = ctx(rd, ins=[inp(ref(*k), o) for k, o in ins], own=ref(*rf), dat=d, outs=outs, signers=sg, r=r); t = list(c.v[1][0].v[1]); t[9] = M(*mp); yield C(0, C(0, *t), *c.v[1][1:])
while n < 6000:
    k = rnd.choice((1, 2, 2, 2, 3, 5)); posters = [rnd.choice((P, P, P, X, h(2), h(0xFE))) for _ in range(k)]; refs = rnd.sample([(a, b) for a in (3, 4, 9, 77, 250) for b in (0, 1, 23, 24, 256)], k + 3); dl = rnd.choice((T, 0, -1, -2**70, 2**62))
    locks = [(refs[i], rnd.choice(stakes[:3]), rnd.choice((V0, VT)), datum(posters[i], dl + rnd.choice((0, 0, 1)))) for i in range(k)]
    kind = rnd.choice(("refunds", "refunds", "mixed", "awards", "one")); reds = [C(1) if kind == "refunds" else C(0, Wq) if kind == "awards" else rnd.choice((C(1), C(0, Wq), C(0, addr(key(P))), C(0, Wq, C(1)), C(1, Wq), C(2))) for _ in range(k)]
    fill = [(refs[k + i], out(rnd.choice((addr(key(P)), Wq, addr(scr(S)))), rnd.choice((V0, VT)))) for i in range(rnd.randrange(4))]
    outs = [out(Wq, l[2]) for l in locks if rnd.random() < .8] + [out(addr(key(P)), V0)]; rnd.shuffle(outs); a = rnd.choice((None, max(dl, 0), max(dl, 0) + 1, max(dl, 0) + 2, max(dl, 0) + 10**6)); sg = {x for x in posters if rnd.random() < .93} | set(rnd.sample([Q, h(1), h(0xF0)], rnd.randrange(3)))
    rs = [[engine.run(p.f, c) if ans(p, c) not in (None, -1) else None for c in tx_runs(locks, reds, outs, sg, rng(a, None), fill)] for p in ps]; n += 1; g = [all(x is not None for x in r) for r in rs]
    ok += g[0]; bad += [x is not None for x in rs[0]] != [x is not None for x in rs[1]]; shapes[kind, k > 1, g[0]] += 1
print(n, "whole transactions,", ok, "accepted by theirs,", bad, "with a run answered differently", dict(shapes))
# the longest refund batch: how many locks fit
for tok in (V0, VT):
  for extra in (0, 40):
    for nm, p in zip(("theirs", "target"), ps):
        best = 0
        for k in range(5, 400, 5):
            locks = [((1 + i // 200, i % 200), stakes[0], tok, datum(P, T - i)) for i in range(k)]; sg = [bytes([i + 1]) * 28 for i in range(extra)] + [P]
            u = [0, 0]; rr = list(tx_runs(locks, [C(1)] * k, [out(addr(key(P)), V0)], sg, rng(T + 1), []))
            x = engine.units(engine.run(p.f, rr[0])); y = engine.units(engine.run(p.f, rr[-1])); big = [max(x[i], y[i]) * k for i in (0, 1)]
            if big[0] <= MEMMAX and big[1] <= CPUMAX: best = k
            else: break
        print("refund batch,", "tokens" if tok is VT else "ada", extra, "extra signers,", nm, "fits about", best, "locks by script budget")
