"""budget.py: does the target ever need more mem or cpu than the organiser's, for one accepted run? If never, it can't miss a batch, whatever else is in the transaction. Corner contexts are repeated on the judge's machine."""
import sys
sys.argv = sys.argv[:1]
from attack import *
two = lambda n: B(n.to_bytes(28, "big")); Wq = addr(key(Q), stakes[1])
def big(np, nn): return M((B(b""), M((B(b""), I(100_000_000)))), *[(two(p + 1), M(*[(B(b"n%030d" % k), I(2**63 - 1)) for k in range(nn)])) for p in range(np)])
vals = dict(ada=V0, tokens=VT, policies=big(110, 1), names=big(1, 110))
ps = [engine.Program(REF), program(TARGET.read_text())]; rows = []; both = []
def one(what, c):
    e = [engine.run(p.f, c) for p in ps]; assert None not in e, what; a, b = map(engine.units, e); rows.append((what, a, b)); both.append(c)
for vn, v in vals.items():
    for ni in (0, 1, 2, 60, 350):
        for no in (0, 1, 2, 60, 350):
            for ns in (0, 1, 2, 60, 130):
                for near in range(4 if no in (1, 60) else 1):      # what the outputs before the payment look like: other wallets, the same but for the datum, the value, the script
                    pre = [out(addr(key(P)), V0), out(Wq, v, C(2, NONE)), out(Wq, val(1)), out(Wq, v, C(0), some(B(S)))][near]
                    ins = [inp(C(0, B(bytes(32)), I(k)), out(addr(key(P)), v)) for k in range(ni)] + [inp(ref(9), out(addr(scr(OWN)), v, C(2, datum())))] + [inp(ref(200), out(addr(key(P)), v))]
                    c = ctx(C(0, Wq), ins=ins, outs=[pre] * no + [out(Wq, v)]); c.v[1][0].v[1][8] = L(*[two(k) for k in range(ns)], B(P)); one(("award", vn, ni, no, ns, near), C(0, C(0, *c.v[1][0].v[1]), *c.v[1][1:]))
for ns in (0, 1, 2, 60, 130):
    for d in (T, 0, -1, 2**63, -2**64, -2**4000, -2**100000):
        for a in (T + 1, 2**63 + 1):
            if a <= d: continue
            for ot in range(0, 300, 100):
                c = ctx(C(1), dat=datum(P, d), r=rng(a), plain=ot, others=[(C(1, ref(20, k)), C(1)) for k in range(ot)]); c.v[1][0].v[1][8] = L(*[two(k) for k in range(ns)], B(P)); one(("refund", ns, d.bit_length(), d < 0, ot), C(0, C(0, *c.v[1][0].v[1]), *c.v[1][1:]))
f = TMP / "budget.txt"; pick = sorted(set(range(0, len(both), 23)) | {len(both) - 1}); f.write_text("\n".join([json.dumps([REF.read_text().strip(), tohex.tohex(TARGET.read_text())])] + [cbor(both[i]).hex() for i in pick]))
got = subprocess.run(["node", str(H / "sc.mjs"), str(f)], capture_output=True, text=True).stdout.split("\n")[:-1]; assert len(got) == len(pick); wrong = over = 0
for i, g in zip(pick, got):
    g = [tuple(map(int, x.split(","))) for x in g.split(" ")]
    for x, w in zip(g, rows[i][1:]):
        if w[0] > 16_500_000 or w[1] > 10**10: over += 1; wrong += x[0]
        else: wrong += x != (1, *w)
print(len(rows), "accepted runs;", len(pick), "repeated on the judge's machine,", wrong, "disagreements,", over, "over the limits")
for kind in ("award", "refund"):
    r = [x for x in rows if x[0][0] == kind]; print(kind, "highest target/theirs: mem %.3f, cpu %.3f" % tuple(max(x[2][k] / x[1][k] for x in r) for k in (0, 1)), "| target dearer in mem or cpu:", sum(x[2][0] > x[1][0] or x[2][1] > x[1][1] for x in r), "| largest", max(r, key=lambda x: x[1][1]))
    print("   smallest saving (mem, cpu):", [min((x[1][k] - x[2][k], x[0]) for x in r) for k in (0, 1)])
