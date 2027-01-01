#!/usr/bin/env python3
"""prof.py NAME [FILE.src] [--wide 90] [--full] [--per]   where a contract's price goes. NAME: secret owner time-lock two-of-three shop swap counter escrow; FILE defaults to the lowest best-*.src.
  Every line: TOTAL = bits + run, in lovelace, averaged over the scored transactions; then the bits, the run, how often it's reached; then the code.
  A line holds a whole subterm when it fits in --wide characters, otherwise its own node, with its parts below it.
  --full: one line a node.  --per: the visits of each scored transaction apart.
prof.py all               one line a contract: price, bits, padding, and how many bits must go for the next 44; proves the tree adds up to the engine's price
prof.py parts NAME [FILE] a FILE with marks, @label before a TERM: totals per label (marks nest; the inner one wins). Defaults to parts/NAME.src, which must be the same program as the best
A builtin's cost is charged to the application or case that gives it its last argument."""
import json, math, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[3]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab/c3"), str(R / "lab")]
import engine, uplc
from engine import C_, MEM, STEP, BI, Bad, K, UNIT, uncbor
NAMES = "secret owner time-lock two-of-three shop swap counter escrow".split()
BIT = 5.5; SL = 100 * .0577 + 16000 * .0000721
lov = lambda c: (c >> 60) * .0577 + (c & MEM - 1) * .0000721
def best(n): return min((R / "candidates/c3" / n).glob("best-*.src"), key=lambda p: int(p.stem.split("-")[1]))
def scored(n):
    f = H / "ctx" / f"{n}.json"; s = R / "lab/c3/work" / f"{n}.json"
    if not f.exists() or f.stat().st_mtime < s.stat().st_mtime:
        f.parent.mkdir(exist_ok=True); f.write_text(json.dumps([r["runs"] for r in json.loads(s.read_text())["rows"] if r["scored"]]))
    return [[uncbor(bytes.fromhex(c)) for c in r] for r in json.loads(f.read_text())]
# ---------- reading, with marks ----------
def read(src):
    """(term, {id(node): label}) of a source with @label marks"""
    ts = uplc.tokens(src); marks = {}
    def rd():
        t = ts.pop(0)
        if t[0] == "@": return ["\0", t[1:], rd()]
        if t not in "([": return t
        out = [] if t == "(" else ["APP"]
        while ts[0] not in ")]": out.append(rd())
        ts.pop(0); return out
    old = uplc.conv
    def conv(x, env):
        if isinstance(x, list) and x[0] == "\0":
            t = tuple(list(conv(x[2], env))); marks[id(t)] = x[1]; keep.append(t); return t
        return old(x, env)
    keep = []; uplc.conv = conv
    try: t = conv(rd(), [])
    finally: uplc.conv = old
    assert not ts, ts[:5]; return t, marks, keep
class N:
    __slots__ = ("t", "kids", "own", "label", "n", "bi", "names", "text", "bits", "run", "vis")
def tree(t, marks=None, at=24, label="-"):
    """nodes with their own bits: a node's bits are what's left after its children's"""
    x = N(); x.t = t; x.n = 0; x.bi = 0; x.label = label = (marks or {}).get(id(t), label); k = t[0]; x.vis = []
    kids = [t[1]] if k in ("lam", "force", "delay") else [t[1], t[2]] if k == "app" else [t[1], *t[2]] if k == "case" else t[2] if k == "constr" else []
    end = uplc.bits(t, at); p = at + 4; x.kids = []
    if k == "constr": p += uplc.varint(t[1])
    for i, c in enumerate(kids):
        if k == "constr" or k == "case" and i: p += 1
        y = tree(c, marks, p, label); p = uplc.bits(c, p); x.kids.append(y)
    x.own = end - at - sum(y.bits for y in x.kids); x.bits = end - at; return x
class Bv:
    __slots__ = ("n", "f", "a")
    def __init__(s, n, f, a): s.n = n; s.f = f; s.a = a
CUR = [None]; CALL = [None]; DYN = {}; BY = {}      # BY: run cost by builtin, summed over the scored transactions. a helper's run is also charged to the part that called it
def comp(x):
    k = x.t[0]; t = x.t; ks = [comp(y) for y in x.kids]; hl = x.label.startswith("helper"); lab = x.label
    def charge(c): l = CUR[0] or lab if hl else lab; DYN[l] = DYN.get(l, 0) + c
    def give(h, v):
        if h.__class__ is Bv:
            if h.f: raise Bad
            a = (*h.a, v)
            if len(a) < engine.ARITY[h.n]: return Bv(h.n, 0, a)
            b = C_[0]; r = BI[h.n](*a); x.bi += C_[0] - b; BY[h.n] = BY.get(h.n, 0) + C_[0] - b; charge(C_[0] - b); return r
        if not callable(h): raise Bad
        CALL[0] = CUR[0] or lab if hl else lab; return h(v)
    def go(e):
        C_[0] += STEP; x.n += 1; charge(STEP)
        if k == "var":
            for _ in range(t[1]): e = e[1]
            return e[0]
        if k == "lam":
            if not hl: return lambda v: ks[0]((v, e))
            def f(v):
                old = CUR[0]; CUR[0] = CALL[0]
                try: return ks[0]((v, e))
                finally: CUR[0] = old
            return f
        if k == "app": h = ks[0](e); return give(h, ks[1](e))
        if k == "con": return engine.constant(t[1], t[2])
        if k == "builtin": return Bv(t[1], engine.FORCES.get(t[1], 0), ())
        if k == "delay": return ("~", ks[0], e)
        if k == "force":
            h = ks[0](e)
            if h.__class__ is tuple and h and h[0] == "~": return h[1](h[2])
            if h.__class__ is not Bv or not h.f: raise Bad
            return Bv(h.n, h.f - 1, h.a)
        if k == "error": raise Bad
        if k == "constr": return K(t[1], [f(e) for f in ks])
        v = ks[0](e); c = v.__class__; nb = len(ks) - 1
        if c is engine.P: i, a = 0, (v.a, v.b); lim = 1
        elif c is list or c is tuple: i, a = (0, (v[0], v[1:])) if v else (1, ()); lim = 2
        elif c is bool: i, a = int(v), (); lim = 2
        elif c is int: i, a = v, (); lim = 1 << 60
        elif c is K: i, a = v.t, v.xs; lim = 1 << 60
        elif v is UNIT: i, a = 0, (); lim = 1
        else: raise Bad
        if nb > lim or not 0 <= i < nb: raise Bad
        r = ks[i + 1](e)
        for y in a: r = give(r, y)
        return r
    return go
def walk(x):
    yield x
    for y in x.kids: yield from walk(y)
def measure(t, ctxs, marks=None):
    """the tree with n (visits) and bi (builtin cost) summed over the scored transactions, .run per transaction in lovelace. Returns (root, fixed run cost)"""
    x = tree(t, marks); f = comp(x); tot = 0; DYN.clear(); BY.clear()
    for runs in ctxs:
        for y in walk(x): y.vis.append(-y.n)
        for c in runs:
            C_[0] = 0; r = f(None)(c); tot += C_[0]
            if r is not UNIT: raise Bad("a scored transaction doesn't end in unit")
        for y in walk(x): y.vis[-1] += y.n
    m = len(ctxs); chk = 0
    def add(y):
        nonlocal chk
        own = y.n * STEP + y.bi; chk += own; y.run = lov(own) / m + sum(add(z) for z in y.kids); return y.run
    add(x); assert chk == tot, "the tree lost some cost"
    runs = sum(len(r) for r in ctxs) / m; return x, runs * lov(100 * MEM + 100 + 2 * STEP), runs
def ownrun(y): return y.run - sum(z.run for z in y.kids)
def named(t, names=("v", )):
    """source text of a term, names by depth"""
    def go(t, env):
        k = t[0]
        if k == "lam":
            ns = []
            while t[0] == "lam": ns.append(f"v{len(env)}"); env = env + [ns[-1]]; t = t[1]
            return f"(\\ {' '.join(ns)} {go(t, env)})"
        if k == "var": return env[-1 - t[1]]
        if k == "app":
            a = []
            while t[0] == "app": a.append(t[2]); t = t[1]
            return "[" + " ".join(go(z, env) for z in [t, *a[::-1]]) + "]"
        if k == "force":
            u = t; n = 0
            while u[0] == "force": u = u[1]; n += 1
            return "#" + u[1] if u[0] == "builtin" and n == engine.FORCES.get(u[1], 0) else f"(! {go(t[1], env)})"
        if k == "delay": return f"(~ {go(t[1], env)})"
        if k == "builtin": return "#" + t[1]
        if k == "error": return "error"
        if k == "case": return "(case " + " ".join(go(z, env) for z in [t[1], *t[2]]) + ")"
        if k == "constr": return "(" + " ".join([f"constr {t[1]}", *[go(z, env) for z in t[2]]]) + ")"
        y, v = t[1], t[2]
        return {"int": lambda: str(v), "bytes": lambda: f"(bytes {v.hex()})" if v else "$", "unit": lambda: "unit", "bool": lambda: str(v).lower(), "nil": lambda: "nil", "data": lambda: f"(data {v})"}[y]()
    return go, t
def show(x, m, wide, full, per):
    go, _ = named(x.t); out = []
    def line(tot, bits, run, n, d, s): out.append(f"{tot:7.0f} {bits:5d}b {run:6.0f}r {n:>5}  {'. ' * d}{s}")
    def rec(y, env, d):
        s = go(y.t, env); v = "/".join(map(str, y.vis)) if per else f"{y.n / m:g}"
        leaf = y.t[0] in ("var", "con", "builtin", "error") or s[0] == "#"
        if leaf or not full and len(s) + 2 * d <= wide: line(y.bits * BIT + y.run, y.bits, y.run, v, d, s); return
        k = y.t[0]
        if k == "lam":
            ns = []; b = r = 0; z = y
            while z.t[0] == "lam": ns.append(f"v{len(env)}"); env = env + [ns[-1]]; b += z.own; r += ownrun(z); z = z.kids[0]
            line(y.bits * BIT + y.run, y.bits, y.run, v, d, f"\\ {' '.join(ns)}      (itself {b * BIT + r:.0f})"); rec(z, env, d + 1); return
        line(y.bits * BIT + y.run, y.bits, y.run, v, d, {"app": "[ function, argument ]", "case": "case"}.get(k, k) + (f" {y.t[1]}" if k == "constr" else "") + f"      (itself {y.own * BIT + ownrun(y):.0f})")
        for z in y.kids: rec(z, env, d + 1)
    rec(x, [], 0); return out
def report(n, f, ctxs):
    p = engine.Program(str(f)); s = engine.score(p, ctxs); x, fixed, runs = measure(p.term, ctxs)
    assert x.bits + 24 == p.bits
    exact = p.size * 44 + s["mem"] * .0577 + s["cpu"] * .0000721
    mine = p.bits * BIT + (p.size * 8 - p.bits) * BIT + x.run + fixed          # program, version 24 bits included, + padding and CBOR head + run
    assert abs(mine - exact) < .06 and math.ceil(exact) == s["award"], (mine, exact)
    return p, s, x, fixed, exact
def main(a):
    o = {k: (a.remove(k) or True) if k in a else False for k in ("--full", "--per")}; wide = 90
    if "--wide" in a: i = a.index("--wide"); wide = int(a[i + 1]); del a[i:i + 2]
    if not a: sys.exit(__doc__)
    if a[0] == "all":
        print(f"{'contract':13} price   = 44 x bytes   + run    | bits  spare  bits to lose for -44 | steps  step cost  builtins | tree total = engine total"); T = 0
        for n in NAMES:
            c = scored(n); p, s, x, fx, e = report(n, best(n), c); st = s["steps"]; T += s["award"]; pay = 8 * (p.size - (1 if p.size < 25 else 2 if p.size < 258 else 3))
            need = p.bits % 8 + 1          # flat always pads with at least one bit
            print(f"{n:13} {s['award']:6} = {p.size * 44:6} ({p.size:3}) + {e - p.size * 44:7.1f} | {p.bits:4}  {pay - p.bits:5}  {need:21} | {st:5.1f}  {st * SL:8.0f}  {e - p.size * 44 - st * SL:8.0f} | {p.size * 44 + x.run + fx:.3f} = {e:.3f}")
        print("total", T); return
    if a[0] == "parts":
        n = a[1]; f = Path(a[2]) if len(a) > 2 else H / "parts" / f"{n}.src"; c = scored(n); t, mk, keep = read(f.read_text())
        same = uplc.text(t) == uplc.text(uplc.parse(best(n).read_text())); x, fx, runs = measure(t, c, mk); d = {}
        for y in walk(x): e = d.setdefault(y.label, [0, 0., 0, 0.]); e[0] += y.own; e[1] += ownrun(y); e[2] += y.n / len(c)
        for l, v in DYN.items(): d[l][3] = lov(v) / len(c)
        size = uplc.size(t); print(f"{n}: {f.name}{'' if same else '  (NOT the best program)'}"); d["fixed: version, head, padding, start"] = [size * 8 - x.bits, fx, 2, fx]
        print("  total  bits   run (its own code)  | total with the helpers it calls | the program's price if this part cost nothing")
        def without(b, r): q = (uplc.bits(t) - b) // 8 + 1; return (q + (2 if q > 23 else 1)) * 44 + x.run + fx - r
        for l, (b, r, st, dy) in sorted(d.items(), key=lambda i: -i[1][0] * BIT - i[1][3]): print(f"{b * BIT + r:7.0f} {b:5}b {r:6.0f}r {st:6.1f} steps | {b * BIT + dy:7.0f} | {'' if l[:5] == 'fixed' else round(without(b, dy)):>7}  {l}")
        print(f"{sum(b * BIT + r for b, r, *_ in d.values()):7.1f}  total    {sum(b * BIT + r for b, _, _, r in d.values()):7.1f}"); return d
    n = a[0]; f = Path(a[1]) if len(a) > 1 else best(n); c = scored(n); p, s, x, fx, e = report(n, f, c)
    print(f"{f.name}: {s['award']} = {p.size} bytes ({p.bits} bits, {p.spare} spare) + {e - p.size * 44:.1f} run ({s['steps']:.1f} steps). Outside the tree: {p.size * 8 - x.bits} bits (version, padding, CBOR head) and {fx:.1f} run.")
    print("  total  bits    run  visits  code"); print("\n".join(show(x, len(c), wide, o["--full"], o["--per"])))
if __name__ == "__main__": main(sys.argv[1:])
