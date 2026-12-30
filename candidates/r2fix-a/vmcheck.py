"""vmcheck.py VARIANT FILE.. : price on the judge's own evaluator (Scalus, protocol 11) and compare verdicts with the compiled reference on N fuzz runs plus the token cases."""
import json, math, random, subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent; var, *files = sys.argv[1:]; sys.argv = ["check", var]; sys.path.insert(0, str(H)); import check
uplc, cost, ctx, fuzz = check.uplc, check.cost, check.ctx, check.fuzz
def head(m, n):
    if n < 24: return bytes([m << 5 | n])
    for k, s in ((24, 1), (25, 2), (26, 4), (27, 8)):
        if n < 1 << 8 * s: return bytes([m << 5 | k]) + n.to_bytes(s, "big")
def cb(d):
    k, v = d
    if k == "I":
        n = v if v >= 0 else -1 - v
        if n < 1 << 64: return head(0 if v >= 0 else 1, n)
        b = n.to_bytes((n.bit_length() + 7) // 8, "big"); return (b"\xc2" if v >= 0 else b"\xc3") + head(2, len(b)) + b
    if k == "B": return head(2, len(v)) + v
    if k == "L": return head(4, len(v)) + b"".join(map(cb, v))
    if k == "M": return head(5, len(v)) + b"".join(cb(a) + cb(b) for a, b in v)
    t, f = v; return head(6, 121 + t if t < 7 else 1280 + t - 7) + head(4, len(f)) + b"".join(map(cb, f))
def vm(lines): 
    r = subprocess.run(["node", str(H.parent / "r2-internals/vm.mjs")], input="\n".join(lines), capture_output=True, text=True); assert r.returncode == 0, r.stderr[-800:]
    return [json.loads(x) for x in r.stdout.splitlines()]
R = random.Random(77); aw = [cb(c).hex() for c in ctx.AWARDS]; tx = []; grp = []
for i in range(1500):
    q = fuzz.gen(R)
    if any(c[1][1][2][1][0] == 1 and all(x[1][1][0] != c[1][1][2][1][1][0] for x in c[1][1][0][1][1][0][1]) for c in q): continue      # own input absent: impossible
    for r in q: tx.append(r); grp.append(i)
P, Q = b"\xab" * 28, b"\xcd" * 28; B, I, M = ctx.B, ctx.I, ctx.M        # legal values only: each policy once, names in order, nothing zero
val = lambda ada, m: M((B(b""), M((B(b""), I(ada)))), *[(B(p), M(*[(B(n), I(q)) for n, q in sorted(ns.items())])) for p, ns in sorted(m.items())])
T = [{}, {P: {b"t": 5}}, {P: {b"t": 4}}, {P: {b"t": 5}, Q: {b"u": 2**62}}, {P: {b"": 1, b"t": 6}}, {P: {b"a": 9, b"t": 5}, Q: {b"u": 1}}, {Q: {b"t": 5}}]
def put(o, v): f = list(o[1][1]); f[1] = v; return ctx.C(0, *f)
for a in T:
    for b in T:
        for q in (100 * ctx.ADA, 100 * ctx.ADA - 1): tx.append(check.context([(ctx.ref(5), put(ctx.out("contract", 1, ctx.datum()), val(100 * ctx.ADA, a)))], [put(ctx.out("builder", 1), val(q, b))], ["poster"], ctx.AWARD("builder"), ctx.ref(5), ctx.datum(), always=True))
grp += range(10**6, 10**6 + len(tx) - len(grp))
def whole(v):
    d = {}
    for g, x in zip(grp, v): d[g] = d.get(g, True) and x
    return d
fz = [cb(c).hex() for c in tx]; ref = (H.parent / f"r2fix-{check.REF[var]}.hex").read_text().strip(); base = whole(x[1] for x in vm([f"r {ref} {a}" for a in fz]))
for p in files:
    t = cost.load(p); h = uplc.encode(t); w = vm([f"a {h} {a}" for a in aw]); assert all(x[1] for x in w), w
    m, c = (round(sum(x[i] for x in w) / len(w)) for i in (2, 3)); s = cost.score(t); g = whole(x[1] for x in vm([f"f {h} {a}" for a in fz]))
    print(Path(p).name, "vm award", math.ceil(len(h) // 2 * 44 + m * .0577 + c * .0000721), len(h) // 2, "bytes", m, c, "| lab", s["award"], s["mem"], s["cpu"], "|", len(base), "transactions", sum(base.values()), "allowed", sum(g[k] != base[k] for k in base), "differences")
    for k in [k for k in base if g[k] != base[k]][:14]:
        c = tx[grp.index(k)]; print("   ", "fuzz" if k < 10**6 else "tokens", "ref", base[k], "cand", g[k], "lock", c[1][1][0][1][1][0][1][0][1][1][1][1][1][1] if k >= 10**6 else "", "pay", c[1][1][0][1][1][2][1][0][1][1][1] if k >= 10**6 else "")
