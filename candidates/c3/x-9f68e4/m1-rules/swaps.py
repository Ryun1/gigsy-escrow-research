#!/usr/bin/env python3
"""swaps.py NAME FILE.src SLACK [--all]   every single change of one node that costs at most SLACK bits more: any leaf for any other leaf or part, any builtin (all the engine
knows, with any number of its forces), arguments and branches in another order, a part replaced by a part inside it, a branch dropped, a node wrapped by a lambda, delay or force.
Prints each one that's right on the scored transactions, its effect in lovelace (run only, and bits), and how many of the stored transactions it gets wrong. Changes that
leave the program the same are left out. Control: the program with one known swap undone has to be found again (control.sh)."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[3]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab/c3"), str(R / "lab"), str(R / "candidates/c3/x-f4d10f/profile")]
import engine, uplc, c3, cases
from engine import uncbor, C_, MEM, STEP
name, f, slack = sys.argv[1], sys.argv[2], int(sys.argv[3])
d = json.loads((R / f"lab/c3/work/{name}.json").read_text()); rows = [r for r in d["rows"] if r["runs"]]
score = [[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in rows if r["scored"]]
rest = None
t0 = uplc.parse(Path(f).read_text()); B0 = uplc.bits(t0)
BASE = [("builtin", b) for b in engine.TAGS.values() if b in engine.BI]
def forced(b):
    o = []; t = b
    for i in range(engine.FORCES.get(b[1], 0) + 1): o.append(t); t = ("force", t)
    return o[::-1]
LEAF = [x for b in BASE for x in forced(b)] + [("con", "int", n) for n in range(-2, 17)] + [("con", "bool", True), ("con", "bool", False), ("con", "unit", ()), ("con", "nil", ()), ("con", "bytes", b""), ("error",)]
def shift(t, by, cut=0):
    """t moved under `by` more binders; None when it uses one that isn't there"""
    k = t[0]
    if k == "var":
        if t[1] < cut: return t
        if t[1] + by < cut: raise KeyError
        return ("var", t[1] + by, "")
    if k in ("lam",): return ("lam", shift(t[1], by, cut + 1), "")
    if k in ("force", "delay"): return (k, shift(t[1], by, cut))
    if k == "app": return ("app", shift(t[1], by, cut), shift(t[2], by, cut))
    if k == "case": return ("case", shift(t[1], by, cut), [shift(b, by, cut) for b in t[2]])
    if k == "constr": return ("constr", t[1], [shift(b, by, cut) for b in t[2]])
    return t
def strip(t):
    k = t[0]
    if k == "var": return ("var", t[1])
    if k in ("lam", "force", "delay"): return (k, strip(t[1]))
    if k == "app": return (k, strip(t[1]), strip(t[2]))
    if k == "case": return (k, strip(t[1]), *map(strip, t[2]))
    if k == "constr": return (k, t[1], *map(strip, t[2]))
    return t
def kids(t):
    k = t[0]
    if k in ("lam", "force", "delay"): return [(t[1], 1 if k == "lam" else 0)]
    if k == "app": return [(t[1], 0), (t[2], 0)]
    if k == "case": return [(t[1], 0), *((b, 0) for b in t[2])]
    if k == "constr": return [(b, 0) for b in t[2]]
    return []
def alts(t, depth):
    k = t[0]
    for v in range(depth): yield ("var", v, "")
    yield from LEAF
    if k == "app": yield ("app", t[2], t[1]); yield ("case", t[2], [t[1]]); yield ("case", t[1], [t[2]])
    if k == "app" and t[1][0] == "app": yield ("app", ("app", t[1][1], t[2]), t[1][2]); yield ("app", t[1][1], ("app", t[1][2], t[2])); yield ("case", t[2], [t[1]])
    if k == "case":
        if len(t[2]) == 1: yield ("app", t[2][0], t[1]); yield ("case", t[2][0], [t[1]]); yield ("case", t[1], [("error",), t[2][0]]); yield ("case", t[1], [t[2][0], ("error",)])
        if len(t[2]) == 2: yield ("case", t[1], t[2][::-1]); yield ("case", t[1], t[2][:1]); yield ("case", t[1], t[2][1:]); yield ("app", ("app", t[2][0], t[1]), t[2][1]); yield ("app", ("app", t[2][1], t[1]), t[2][0])
    if k == "lam" and t[1][0] == "lam": 
        try: yield shift(t[1], -1)
        except KeyError: pass
    # a part inside it, in its place
    def inner(u, dep):
        for c, b in kids(u):
            try: yield shift(c, -(dep + b))
            except KeyError: pass
            yield from inner(c, dep + b)
    yield from inner(t, 0)
    yield ("lam", shift(t, 1), ""); yield ("delay", t); yield ("force", t)
def places(t, depth, mk):
    yield t, depth, mk
    k = t[0]
    if k == "force":     # a builtin with its forces is one leaf
        u = t
        while u[0] == "force": u = u[1]
        if u[0] == "builtin": return
    if k == "lam": yield from places(t[1], depth + 1, lambda x: mk(("lam", x, "")))
    elif k in ("force", "delay"): yield from places(t[1], depth, lambda x: mk((k, x)))
    elif k == "app": yield from places(t[1], depth, lambda x: mk(("app", x, t[2]))); yield from places(t[2], depth, lambda x: mk(("app", t[1], x)))
    elif k in ("case", "constr"):
        if k == "case": yield from places(t[1], depth, lambda x: mk(("case", x, t[2])))
        for i, b in enumerate(t[2]): yield from places(b, depth, lambda x, i=i: mk((k, t[1], [*t[2][:i], x, *t[2][i + 1:]])))
def run_cost(g):
    m = c = 0
    for s in score:
        for x in s:
            engine.LIMIT[0] = 1000 * 100 * MEM
            r = engine.run(g, x)
            if r is None: return None
            a, b = engine.units(r); m += a; c += b
    n = len(score); return round(m / n) * .0577 + round(c / n) * .0000721
def show(t):
    """as .src text; a name bound outside t is written ^n, n binders out"""
    names = [0]
    def go(t, env):
        k = t[0]
        if k == "var": return env[-1 - t[1]] if t[1] < len(env) else f"^{t[1] - len(env)}"
        if k == "lam": names[0] += 1; v = f"v{names[0]}"; return f"(\\ {v} {go(t[1], env + [v])})"
        if k == "app":
            a = []
            while t[0] == "app": a.append(t[2]); t = t[1]
            return "[" + " ".join(go(x, env) for x in [t, *a[::-1]]) + "]"
        if k == "force":
            u = t; n = 0
            while u[0] == "force": u = u[1]; n += 1
            return "#" + u[1] if u[0] == "builtin" and n == engine.FORCES.get(u[1], 0) else f"(! {go(t[1], env)})"
        if k == "delay": return f"(~ {go(t[1], env)})"
        if k == "builtin": return "#" + t[1] + ("" if not engine.FORCES.get(t[1], 0) else "(unforced)")
        if k == "error": return "error"
        if k == "case": return "(case " + " ".join(go(x, env) for x in [t[1], *t[2]]) + ")"
        return {"bool": lambda: str(t[2]).lower(), "unit": lambda: "unit", "nil": lambda: "nil", "bytes": lambda: "$" if not t[2] else t[2].hex()}.get(t[1], lambda: str(t[2]))()
    return go(t, [])
def wrong(g):
    global rest
    if rest is None: rest = [([uncbor(bytes.fromhex(c)) for c in r["runs"]], r["want"]) for r in rows]; rest.extend(([c], False) for c in cases.extra(sorted(rows, key=lambda r: not r["scored"]))); __import__("random").Random(1).shuffle(rest)
    engine.LIMIT[0] = 6000 * 100 * MEM; n = 0
    for cs, w in rest:
        try: ok = all(engine.run(g, c) is not None for c in cs)
        except engine.Over: ok = False
        n += ok != w
        if n >= 5: break      # 5 stands for 5 or more
    return n
base = run_cost(engine.comp(t0)); print(f"{f}: {B0} bits, run {base:.3f}, price {44 * uplc.size(t0) + base:.3f}")
seen = {repr(strip(t0))}; made = right = 0; out = []
for t, depth, mk in places(t0, 0, lambda x: x):
    for a in alts(t, depth):
        p = mk(a); b = uplc.bits(p)
        if b - B0 > slack: continue
        s = repr(strip(p))
        if s in seen: continue
        seen.add(s); made += 1
        try: g = engine.comp(p); r = run_cost(g)
        except (engine.Unsupported, engine.Over): continue
        except Exception as e:
            if not isinstance(e, (TypeError, ValueError, AttributeError, KeyError, OverflowError, MemoryError)): raise
            print("engine error", type(e).__name__, show(a)[:80]); continue
        if r is None: continue
        right += 1; w = wrong(g); out.append((r - base, b - B0, w, show(t)[:90] if t[0] != "var" else t[2], show(a)[:90] if a[0] != "var" else f"var {a[1]}", p))
print(f"{made} different programs made, {right} right on the scored transactions, {sum(o[2] == 0 for o in out)} right on all {len(rest or [])}")
for dr, db, w, a, b, p in sorted(out, key=lambda o: (o[2] > 0, o[0])):
    if w == 0 or "--all" in sys.argv or dr < 0: print(f"{dr:+9.3f} run {db:+4d} bits {w:6d} wrong   {a}  =>  {b}")
fin = [p for dr, db, w, a, b, p in out if w == 0 and 44 * uplc.size(p) + base + dr < 44 * uplc.size(t0) + base - 1e-9]
print(len(fin), "cheaper and right"); [print(show(p)) for p in fin]
