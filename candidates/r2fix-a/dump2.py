"""dump2.py VARIANT TEST OUT [N] [SEED]: write check.py's transactions (ledger-true contexts for that variant) for the Rust search."""
import sys; from pathlib import Path
R0 = Path(__file__).resolve().parents[2]; var, test, outp, *n = sys.argv[1:]
G = []; T = {}; O = []
def it(d):
    if d is None: d = ("C", (9, []))
    k, v = d
    if k in "IB": key = (k, v)
    elif k == "C": key = ("C", v[0], *[it(x) for x in v[1]])
    elif k == "L": key = ("L", *[it(x) for x in v])
    else: key = ("M", *[y for a, b in v for y in (it(a), it(b))])
    i = T.get(key)
    if i is None: i = T[key] = len(O); O.append(key)
    return i
sys.argv = ["check.py", var]; ns = {"__name__": "x", "__file__": str(R0 / "candidates/r2fix-a/check.py")}
exec(compile((R0 / "candidates/r2fix-a/check.py").read_text(), "check.py", "exec"), ns)
fuzz, ctx = ns["fuzz"], ns["ctx"]; REAL = object(); P = str(R0 / "candidates/exact-219-12702.src")
cur = []
if test in ("targeted", "deco", "swap"): sys.path.insert(0, str(R0 / "candidates/auto")); import core
ns["cost"].load = lambda p: REAL if "Ennyw-1193" in str(p) else None
if test == "awards": G += [[it(c)] for c in ctx.AWARDS]
elif test == "refunds":
    G += [[it(c)] for c in [ctx.spend(p, ctx.REFUND, lock=l, lo=lo, hi=hi, first=f) for p, l, lo, hi in [([("poster", 100)], 100, ctx.DEADLINE + 1000, None), ([], 7000, ctx.DEADLINE + 5 * ctx.HOUR, ctx.DEADLINE + 9 * ctx.HOUR)] for f in (True, False)]]
elif test in ("targeted", "deco", "swap"):
    import types; src = (R0 / "candidates/r2-super/dump.py").read_text(); ctx.context = ns["_ctx"]       # core builds raw contexts; fix() repairs them
    pre = src[:src.index("which,outp,n,seed")]; m = {"__name__": "d", "__file__": str(R0 / "candidates/r2-super/dump.py")}; exec(compile(pre, "dump", "exec"), m)
    import random; C, M, B, I, h28 = ctx.C, ctx.M, ctx.B, ctx.I, ctx.h28; tagged, pick = ns["tagged"], ns["pick"]
    def fix(runs):
        """one redeemer per script input (some other scripts are native), minting policy and script withdrawal; tagged payouts for the C family"""
        if not runs or not runs[0]: return []
        f = list(runs[0][1][1][0][1][1]); ins = [(x[1][1][0], x[1][1][1]) for x in f[0][1]]; mine = {repr(c[1][1][2][1][1][0]): c[1][1][1] for c in runs if c[1][1][2][1][0] == 1}; reds = []
        for r, o in ins:
            if o[1][1][0][1][1][0][1][0] != 1: continue
            if repr(r) in mine: reds.append((C(1, r), mine[repr(r)]))
            elif ns["ours"](o) or pick(r, ins) % 2: reds.append((C(1, r), C(1)))
        for p, _ in f[4][1]:
            if pick(p, ins) % 3 == 0: reds.append((C(0, p), I(0)))
        for k, _ in f[6][1]:
            if k[0] == "C" and k[1][0] == 1 and pick(k, ins) % 2: reds.append((C(2, k), I(0)))
        res = []
        for c in runs:
            tx, red, pur = c[1][1]; g = list(tx[1][1]); q = reds if pur[1][0] == 1 else reds + [(pur, red)]
            if ns["TAGGED"]: g[2] = ("L", tagged(ins, g[2][1]))
            g[9] = M(*q); res.append(C(0, C(0, *g), red, pur))
        return res
    N, R = int(n[0]), random.Random(int(n[1]))
    def rep(d, m_):
        if d is None: return d
        if repr(d) in m_: return m_[repr(d)]
        k, v = d
        return (k, (v[0], [rep(x, m_) for x in v[1]])) if k == "C" else (k, [rep(x, m_) for x in v]) if k == "L" else (k, [(rep(a, m_), rep(b, m_)) for a, b in v]) if k == "M" else d
    key, scr = (lambda b: C(0, h28(b))), (lambda b: C(1, h28(b)))
    for _ in range(N):
        q = core.targeted(R) if test == "targeted" or R.random() < .75 else fuzz.gen(R)
        if test == "deco": q = m["deco"](R, q)
        if test == "swap":
            w = {}
            if R.random() < .6: w[repr(R.choice([key(2), key(2), key(3), scr(0x5d)]))] = scr(1)
            if R.random() < .5: w[repr(R.choice([scr(0x5d), scr(0x5d), key(3), key(2)]))] = R.choice([key(0x5c), key(0x5c), key(2)])
            q = [rep(c, w) for c in q]
        q = [it(c) for c in fix(q)]
        if q: G.append(q)
else:
    # every test calls ok(real, ..) for all runs of a transaction, then ok(candidate, ..): a candidate call closes the group
    def grouped(t, c):
        if t is REAL: cur.append(it(c))
        elif cur: G.append(cur[:]); cur.clear()
        return True
    def alone(t, c):
        if t is REAL: G.append([it(c)])
        return True
    for one in test.split("+"): fuzz.ok = alone if one == "marker" else grouped; cur.clear(); ns["main"](one, P, *n)
if var in ("b", "eb", "fb"):   # a spend whose own input is absent cannot reach a script; these variants' programs need not refuse it
    def possible(g):
        for c in g:
            tx, red, pur = O[c][2], O[c][3], O[c][4]; p = O[pur]
            if p[1] == 1 and len(p) > 2 and all(O[i][2] != p[2] for i in O[O[tx][2]][1:]): return False
        return True
    k = len(G); G = [g for g in G if possible(g)]; print("dropped", k - len(G), "impossible groups")
with open(outp, "w") as f:
    f.write(f"{len(O)} {len(G)}\n")
    for k in O: f.write({"I": lambda: f"I {k[1]}", "B": lambda: f"B {k[1].hex()}"}.get(k[0], lambda: k[0] + " " + " ".join(map(str, k[1:])))() + "\n")
    for g in G: f.write(" ".join(map(str, g)) + "\n")
print(test, len(O), "terms", len(G), "groups")
