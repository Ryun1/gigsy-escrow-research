"""check.py VARIANT TEST CANDIDATE [N] [SEED]: the Round 1 tests against a Round 2 reference compiled by mkref.py.
VARIANT a b c cn d e f ea fa eb fb ec fc. TEST fuzz|ledger|grid|redeem|marker|samekey|datumwinner|tokens|creds|price.
Contexts are made ledger-true first: one redeemer per script input that is not a native script, and tagged payouts for the C family."""
import importlib.util, itertools, sys, zlib
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "lab"))
import uplc, ctx, cost
from ctx import C, I, B, L, M
REF = {v: f"{v[0]}/ref-{v.upper()}" for v in "a b c d e f ea fa eb fb ec fc ed fd ev fv dq eq fq eg".split()} | {"cn": "c/ref-C-nocount"}
var = sys.argv[1]; TAGGED = "c" in var; pick = lambda *x: zlib.crc32(repr(x).encode())
# ---- a builtin lab/uplc.py lacks
_run = uplc.run_builtin
def run_builtin(n, a):
    if n == "valueContains":
        uplc.need(a[0][0] == a[1][0] == "value"); x, y = a[0][1], a[1][1]; uplc.need(all(q >= 0 for q in [*x.values(), *y.values()]))
        cpu = 213283 if len(x) < len(y) else 618401 + 1998 * len(x) + 28258 * len(y)
        return ("bool", all(x.get(k, 0) >= q for k, q in y.items())), cpu, 1
    if n == "mapData":                                          # only the exact-value references use it
        uplc.need(a[0][0] == "list" and all(e[0] == "pair" for e in a[0][1])); return ("data", ("M", [(e[1][1], e[2][1]) for e in a[0][1]])), 68246, 32
    return _run(n, a)
uplc.run_builtin = run_builtin; uplc.ARITY.setdefault("mapData", 1)
# ---- ledger-true contexts
_ctx = ctx.context
def script_inputs(inputs): return [(r, o) for r, o in inputs if o[1][1][0][1][1][0][1][0] == 1]
def ours(o): return o[1][1][0][1][1][0] == C(1, ctx.h28(ctx.SCRIPT))
def tagged(inputs, outputs, always=False):
    mine = [r for r, o in inputs if ours(o)] or [r for r, o in inputs] or [ctx.ref(5)]; res = []
    for i, o in enumerate(outputs):
        if o[0] != "C" or len(o[1][1]) != 4: res.append(o); continue
        a, v, d, s = o[1][1]; k = pick(inputs, outputs, i) % 40; r = mine[k % len(mine)]
        t = [C(0), C(2, C(1, r)), C(1, r[1][1][0]), C(2, C(0, r)), C(2, ctx.datum()), C(2, r[1][1][0]), C(2, C(1, *r[1][1])), C(2, C(0, *r[1][1], I(0))), C(2, inputs[k % len(inputs)][0] if inputs else ctx.ref(1)), C(2, inputs[-1][0] if inputs else ctx.ref(2))]
        res.append(C(0, a, v, t[k] if k < len(t) and not always else C(2, r), s))
    return res
def context(inputs, outputs, signers, red, own, d, lo=None, hi=None, purpose=None, always=False):
    if TAGGED: outputs = tagged(inputs, outputs, always)
    c = _ctx(inputs, outputs, signers, red, own, d, lo, hi, purpose); tx, rd, pur = c[1][1]; f = list(tx[1][1]); reds = []
    for r, o in script_inputs(inputs):
        if not ours(o) and pick(r, inputs) % 2: continue        # a native script: no redeemer
        reds.append((C(1, r), red if r == own else C(1)))
    if pur[1][0] != 1: reds.append((pur, red))
    f[9] = M(*reds); return C(0, C(0, *f), rd, pur)
if TAGGED:
    ctx.context = lambda *a, **k: context(*a, always=True, **k); W, P1, D, H, S = ctx.AWARD, ctx.P1, ctx.DEADLINE, ctx.HOUR, ctx.spend
    ctx.AWARDS = [S(*a, first=f, **k) for a, k in [((P1, W("builder")), {}), ((P1, W("builder")), dict(lo=D - H, hi=D)), (([("builder", 7000)], W("builder")), dict(lock=7000)),
        (([("thief", 100)], W("thief")), {}), (([("thief", 3), ("builder", 100)], W("builder")), {}), (([("builder*", 100)], W("builder*")), {})] for f in (True, False)]
ctx.context = context
_load = cost.load
def load(p): return _load(R / f"candidates/r2fix-{REF[var]}.hex" if "Ennyw-1193" in str(p) else p)
cost.load = load
import fuzz                                                     # the lab's modules copy ctx's names, so patch first
def mod(p):
    s = importlib.util.spec_from_file_location(Path(p).stem, R / p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def creds(cand):
    """Winners with odd credentials (tags 0-3, extra or missing fields, any hash), paid at that very address or at its well-formed twins."""
    t, real = cost.load(cand), cost.load("Ennyw-1193"); own, A, d = ctx.ref(5), 100 * ctx.ADA, ctx.datum(); n = yes = bad = 0; h = ctx.h28
    hs = [h(1), h(2), h(ctx.SCRIPT), B(b""), I(1), C(0, h(1)), L(h(1))]
    cr = [C(t_, x, *e) for t_ in (0, 1, 2, 3) for x in hs for e in ((), (I(0),), (h(1),))] + [C(0), C(1), I(0), h(1), L(h(1)), M()]
    st = [(C(1),), (C(0, C(0, C(0, h(0x11)))),), (), (C(1), C(1)), (I(0),)]
    good = [C(0, C(t_, h(x)), C(1)) for t_ in (0, 1) for x in (1, 2)]
    for c0, s, at in itertools.product(cr, st, (0, 1)):
        w = C(at, c0, *s); legal = at == 0 and c0[0] == "C" and c0[1][0] < 2 and len(c0[1][1]) == 1 and c0[1][1][0][0] == "B" and len(c0[1][1][0][1]) == 28 and s in st[:2]
        for paid, sg, tag, lo in itertools.product((A, A - 1), (["poster"], ["builder"]), (0, 1), (None, ctx.DEADLINE + 1)):
            outs = [C(0, a, ctx.value(paid), C(0), C(1)) for a in ([w] if legal else good)]
            c = context([(own, ctx.out("contract", A, d)), (ctx.ref(9), ctx.out("poster", A))], outs, sg, C(tag, w), own, d, lo)
            r, g = fuzz.ok(real, c), fuzz.ok(t, c); n += 1; yes += r; bad += r != g
            if r != g and bad < 4: print("DIFF real", r, "candidate", g, w, paid, sg, tag, lo)
    print(f"{Path(cand).name}: {n} odd credentials, {yes} allowed, {bad} differences")
def main(test, cand, *n):
    n = list(map(int, n)); sys.argv = [test, cand]
    if test == "fuzz": fuzz.main(cand, *n)
    elif test == "ledger": mod("lab/ledger.py").main(cand, *n)
    elif test in ("grid", "redeem"): mod(f"lab/{test}.py").main(cand)
    elif test == "marker": mod("lab/marker.py").main(cand, cost.load("Ennyw-1193"))
    elif test in ("samekey", "datumwinner"): mod(f"candidates/lead-b/{test}.py")
    elif test == "tokens": mod("candidates/r2-value/tokens.py")
    elif test == "creds": creds(cand)
    elif test == "price": s = cost.score(cost.load(cand)); print(Path(cand).name, {k: round(v, 1) for k, v in s.items()}, 8 * (s["bytes"] - 2) - s["bits"], "spare")
if __name__ == "__main__": main(*sys.argv[2:])
