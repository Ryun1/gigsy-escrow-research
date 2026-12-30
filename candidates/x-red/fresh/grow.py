"""grow.py: what one more input, output, signer, etc. costs each program (mem, cpu), so whether ours can ever need more budget than the reference."""
import sys; sys.path[:0] = ["lab/r2", "lab"]
import engine, gen
from tx import *
cfg = gen.load_config("round2"); PS = [gen.reference(cfg), engine.Program("candidates/r3-orch/snap5.hex")]; A = 100 * ADA; KEY = addr("builder"); good = C(0, h28(1), I(DEADLINE))
wide = lambda n: C(0, B(bytes([1 + n // 250]) + bytes([n % 250]) * 31), I(0)); toks = tuple((bytes([i]) * 28, b"t%d" % j, 5) for i in range(1, 6) for j in range(4))
def t(act, ni=0, no=0, ns=0, tk=(), nr=0, nl=0, nc=0, d=good):
    return Tx(cfg, [Lock(wide(700), datum=d, act=act, toks=tk)], [(wide(i), out("poster", A)) for i in range(ni)], [out("poster", A, tk)] * no + [out(KEY, A, tk)], [0] * ns + [1], lo=DEADLINE + 1,
              look=[C(0, wide(800 + i), out("poster", A)) for i in range(nl)], tail=[(C(1, wide(i)), I(0)) for i in range(nr)], certs=[C(5, scr(i % 9)) for i in range(nc)])
def cost(p, x): r = engine.run(p.f, x.runs()[0]); return None if r is None else (r >> 60, r & engine.MEM - 1)
worse = 0
for name, act in (("award", ("award", KEY)), ("refund", ("refund",))):
    b = [cost(p, t(act)) for p in PS]; print(name, "smallest: reference", b[0], "ours", b[1])
    for k, kw in dict(inputs=dict(ni=1), outputs=dict(no=1), signers=dict(ns=1), refinputs=dict(nl=1), certs=dict(nc=1), redeemers=dict(nr=1), tokens=dict(tk=toks), bigdatum=dict(d=C(0, h28(1), I(DEADLINE), B(bytes(4000))))).items():
        for m in (1, 40):
            z = {a: (v * m if isinstance(v, int) else v) for a, v in kw.items()}; c = [cost(p, t(act, **z)) for p in PS]
            if None in c: print(f"  {k} x{m}: refused by", [i for i, x in enumerate(c) if x is None]); continue
            d = [tuple(x - y for x, y in zip(c[i], b[i])) for i in (0, 1)]; w = c[1][0] > c[0][0] or c[1][1] > c[0][1] or d[1][0] > d[0][0] or d[1][1] > d[0][1]; worse += w
            print(f"  {k} x{m}: adds, reference {d[0]} ours {d[1]}", "OURS GROWS FASTER" if w else "")
print("cases where ours grows faster or costs more:", worse)
