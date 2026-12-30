"""step2.py EXTRA_BITS [c10|snap] [data] [tagopen]: E + S + R together, up to EXTRA_BITS over W26's 48 (E tailList 15, S `case X error unit` 21, R a variable 12).
data: the map waits unopened, 15 bits more to spend. tagopen: E must also prove tag = 0 (17 bits more)."""
import sys, time; sys.path.insert(0, "candidates/x15"); from triple import *
XB = int(sys.argv[1]); SNAP = "snap" in sys.argv; DATA = "data" in sys.argv; TAG = "tagopen" in sys.argv
TOTAL = 48 + XB + 15 * DATA + 17 * TAG; t0 = time.time()
def md(m): return M(*[(p.a, p.b) for p in m]) if DATA else m
SC_S = ["range", "more", "cr"]; CR = [C(0, W), INFO]
# ---- S: one-hole contexts, grouped by what they do to a set of sample values
def b_(x, k=0): return comp(functools.reduce(lambda t, _: ("force", t), range(FORCES.get(x, 0)), ("builtin", x)))(None)
FN = [lambda x: UNIT, lambda x: x, lambda x: [], lambda x: lambda y: UNIT, lambda x: lambda y: x, lambda x: lambda y: y] + [b_(x) for x in ("headList", "tailList", "nullList", "unMapData", "unListData", "unConstrData", "chooseList", "ifThenElse", "chooseUnit", "chooseData", "equalsData", "constrData", "dropList", "mkCons", "equalsInteger", "lessThanInteger", "addInteger")]
FN += [b_("chooseList")(l) for l in ([], [I(0)])] + [b_("chooseList")(l)(x) for l in ([], [I(0)]) for x in ([], (), (pr(3),), [I(0)], UNIT)] + [b_("ifThenElse")(b) for b in (True, False)] + [b_("dropList")(n) for n in (0, 1, 2)] + [b_("equalsInteger")(n) for n in (0, 1, 2)] + [b_("equalsData")(C(0))]
U = [[], [I(0)], [C(0)], [C(0), I(0)], [L(), L(), L()], (), (pr(3),), (pr(3), pr(4)), (pr(3), pr(4), pr(5)), 0, 1, 2, 3, 6, 2**64, -1, True, False, UNIT, I(0), I(1), C(0), C(1), C(1, I(0)), C(2), L(), L(I(0)), M(), md((pr(3),)) if DATA else M((I(0), I(1))), M((I(0), I(1)), (I(1), I(1))), h28(1), b"", b"x", pr(3), P(0, []), P(1, []), P(1, [I(0)]), K(0, []), K(1, []), K(0, [I(0)]), K(1, [UNIT]), RNG[0], [INFO], CR] + FN
def wrap(t):                                            # put [#unMapData _] round the hole
    k = t[0]
    if k == "var": return ("app", ("builtin", "unMapData"), t) if t[2] == "X" else t
    if k in ("lam", "force", "delay"): return (k, wrap(t[1]), *t[2:])
    if k == "app": return ("app", wrap(t[1]), wrap(t[2]))
    if k == "case": return ("case", wrap(t[1]), [wrap(x) for x in t[2]])
    if k == "constr": return ("constr", t[1], [wrap(x) for x in t[2]])
    return t
HS = gen(3, hole=True); classes = {}; nS = 0
def addS(b, t):
    try: f = comp(t)
    except engine.Unsupported: return
    sig = []
    for i, v in enumerate(U):
        C_[0] = 0
        try: sig.append(f((RNG[0], ([INFO], (CR, (v, None))))) is UNIT)
        except BADX: sig.append(False)
    if any(sig) and not all(sig): classes.setdefault(tuple(sig), (b, t, f))
import pickle, os
SB = 35; CF = f"candidates/x15/S{'data' if DATA else ''}.pkl"; smax = SB
if os.path.exists(CF): nS, cl = pickle.load(open(CF, "rb")); classes = {k: (b, t, comp(t)) for k, (b, t) in cl.items()}
else:
    for b in range(0, SB + 1):
        for t in HS(b, 0, 1): nS += 1; addS(b, t)
    if DATA:
        for b in range(0, 28):
            for t in HS(b, 0, 1): nS += 1; addS(b + 15, wrap(t))
    pickle.dump((nS, {k: v[:2] for k, v in classes.items()}), open(CF, "wb"))
print(f"S: {nS} contexts to {min(smax, 36)} bits, {len(classes)} different behaviours [{time.time() - t0:.0f}s]", flush=True)
def S(f, v, g):
    C_[0] = 0
    try: return f((g, ([INFO], (CR, (v, None))))) is UNIT
    except BADX: return False
# ---- R: least bits for each S
RT = gen(5); RC = [(x == [], 1, x) for x in EXTRA] if SNAP else [(k == 1, k, []) for k in (1, 0, 2, 3, 6, 7, 2**40, 2**64)]
RF = f"candidates/x15/R{'data' if DATA else ''}{'snap' if SNAP else 'c10'}.pkl"
if os.path.exists(RF): nR, us = pickle.load(open(RF, "rb")); use = [(x, b, t, comp(t), rb, rt) for x, b, t, rb, rt in us]
else:
    seen = {}; nR = 0
    for b in range(4, 37):
        for t in RT(b, 0, 0):
            nR += 1
            try: f = comp(t)
            except engine.Unsupported: continue
            vs = [spine(f, mkenv([k, x, RNG[1], [INFO], CR]), []) for _, k, x in RC]
            if vs[0] is None: continue
            ks = tuple(None if v is None else key(v) for v in vs)
            if ks[0] in ks[1:]: continue
            seen.setdefault(ks, (b, t, vs))
    RL = sorted(seen.values(), key=lambda x: x[0]); print(f"R: {nR} terms to 36 bits, {len(RL)} usable [{time.time() - t0:.0f}s]", flush=True)
    use = []
    for b, t, f in classes.values():
        for rb, rt, vs in RL:
            if b + rb > 85: break
            if S(f, vs[0], RNG[1]) and not any(v is not None and S(f, v, RNG[1]) for v in vs[1:]): use.append((b + rb, b, t, f, rb, rt)); break
    pickle.dump((nR, [(x, b, t, rb, rt) for x, b, t, _, rb, rt in use]), open(RF, "wb"))
use = [u for u in use if u[0] + 11 <= TOTAL]
use.sort(key=lambda x: x[0]); print(f"S with an R in budget: {len(use)}; least S + R: {use[0][0] if use else None} bits [{time.time() - t0:.0f}s]", flush=True)
# ---- E
TG = (0, 1, 2, 3, 7, 2**64) if TAG else (0,)
CAS = sorted([(x == [] and len(m) == 1 and k == 0, x, m, g, k) for x in EXTRA for m in MAPS for g in RNG for k in TG], key=lambda c: not c[0])
NM = ["fields", "tag", "w", "range", "more", "cr"]; res = []; emax = TOTAL - use[0][0] if use else 0
for named in (0, 1):
    T = gen(6 + named); lim = min(emax - 4 * named, 44 if LITE else 38 if named else 36); ts = [(b, t) for b in range(4, lim + 1) for t in T(b, 0, 0)]
    if DATA: A = gen(6 + named, atom=True); ts += [(b, t) for b in range(27, emax - 4 * named + 1) for t in A(b, 0, 1)]
    
    for nils in range(4):
        cs = [(ok, g, mkenv(([x] if named else []) + [[W] + x, k, W, g, [INFO], CR]), ([] if named else [x]) + [md(m)] + [[]] * nils) for ok, x, m, g, k in CAS]
        good = [c for c in cs if c[0]]; bad = [c for c in cs if not c[0]]; sv = 0
        for b, t in ts:
            f = comp(t); gv = []
            for _, g, e, a in good:
                v = spine(f, e, a)
                if v is None: break
                gv.append((v, g))
            else:
                gk = {key(v) for v, _ in gv}; bv = []
                for _, g, e, a in bad:
                    v = spine(f, e, a)
                    if v is None: continue
                    if key(v) in gk: break
                    bv.append((v, g))
                else:
                    sv += 1
                    for sr, sb, st, sf, rb, rt in use:
                        if b + 4 * named + sr > TOTAL: break
                        if all(S(sf, v, g) for v, g in gv) and not any(S(sf, v, g) for v, g in bv): res.append((b + 4 * named + sr, named, nils, t, st, rt))
        print(f"E, extra {'named' if named else 'waiting'}, {nils} NILs: {len(ts)} terms to {max([b for b, _ in ts] or [0])} bits, {sv} separate, {sum(r[1:3] == (named, nils) for r in res)} complete answers [{time.time() - t0:.0f}s]", flush=True)
res.sort(key=lambda r: r[0])
for tot, named, nils, t, st, rt in res[:24]:
    print(f"  +{tot - 48 - 15 * DATA:3}", "named  " if named else "waiting", nils, "NIL | E", uplc.text(t, tuple(reversed((["extra"] if named else []) + NM))), "| S", uplc.text(st, ("X", *reversed(SC_S))), "| R", uplc.text(rt, ("cr", "more", "range", "fields", "tag")))
for sr, sb, st, sf, rb, rt in use[:6]: print(f"  S + R {sr} = {sb} + {rb}: S", uplc.text(st, ("X", *reversed(SC_S))), "| R", uplc.text(rt, ("cr", "more", "range", "fields", "tag")))
print("answers in budget:", len(res))
