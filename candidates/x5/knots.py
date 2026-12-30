"""Enumerates every typed way to write "find the first h of a list with p h, then hit", ranks by size and run time.
Types: D data, L builtin list, P test (D->bool), K continuation, S the loop itself (a recursive arrow). R the result.
usage: knots.py SLACK      (keeps terms up to SLACK bits above the best of each protocol)"""
import sys, itertools, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lab"))
import uplc
V = 12; ID = "(\\ z z)"
class Gen:
    """All terms of type `args -> R` within a bit budget; self has type selfty -> R, the continuation kty -> R"""
    def __init__(g, selfty, kty): g.S, g.K, g.m = selfty, kty, {}
    def simple(g, ty, ctx, b):
        key = ty, ctx, b
        if key in g.m: return g.m[key]
        o = [(V, f"v{i}") for i, t in enumerate(ctx) if t == ty] if b >= V else []
        def wrap(name, c, src):
            if b >= V + c: o.extend((k + c, f"[#{name} {x}]") for k, x in g.simple(src, ctx, b - c) if x[0] == "v")
        if ty == "L": wrap("unListData", 15, "D"); wrap("tailList", 19, "L")
        if ty == "D": wrap("listData", 15, "L"); wrap("headList", 19, "L")
        if ty == "B":
            o = [(c + d + 4, f"[{p} {x}]") for c, p in g.simple("P", ctx, b - 16) for d, x in g.simple("D", ctx, b - 4 - c)] if b >= 28 else []
        g.m[key] = o; return o
    def apps(g, head, tys, ctx, b):
        if not tys: return [(0, head)]
        return [(c + 4 + d, y) for c, x in g.simple(tys[0], ctx, b - 4) for d, y in g.apps(f"[{head} {x}]", tys[1:], ctx, b - 4 - c)]
    def calls(g, name, full, args, ctx, b):
        o = []
        for i, t in enumerate(ctx):
            k = len(full) - len(args)
            if t == name and k >= (name == "S") and full[k:] == args: o += [(c + V, x) for c, x in g.apps(f"v{i}", full[:k], ctx, b - V)]
        return o
    LOW = dict(pre=100, use=24, loop=75, miss=36)
    def goal(g, args, ctx, b, mode, lists=1):
        """mode: pre (no loop yet), use (first call), loop (inside it, element not yet tested), miss (tested: go on).
        lists: how many more lists this path may open (one before the first call, one in each round of the loop)."""
        key = args, ctx, b, mode, lists
        if key in g.m: return g.m[key]
        if b < g.LOW[mode]: return []
        o = []; n = len(ctx)
        if args: o += [(c + 4, f"(\\ v{n} {x})") for c, x in g.goal(args[1:], ctx + (args[0],), b - 4, mode, lists)]
        if mode in ("use", "miss"): o += g.calls("S", g.S, args, ctx, b)
        if lists and len(args) < 3:
            for c, l in g.simple("L", ctx, b - 6 - g.LOW[mode]): o += [(c + d + 6, f"(case {l} {x})") for d, x in g.goal(("D", "L") + args, ctx, b - 6 - c, mode, 0)]
        if mode == "loop" and not args:
            for c, t in g.simple("B", ctx, b - 7 - 16 - 36 + 4):
                for d, h in ([(16, ID)] if g.K is None else g.calls("K", g.K, (), ctx, b - 43 - c)):
                    o += [(c + d + e + 7, f"(case {t} {m} {h})") for e, m in g.goal((), ctx, b - 7 - c - d, "miss", lists)]
        if mode == "pre":                                                              # [(\\self. use) loop]
            for c, s in g.goal(g.S, ctx, b - 32, "loop"):
                o += [(c + d + 8, f"[(\\ v{n} {x}) {s}]") for d, x in g.goal(args, ctx + ("S",), b - 8 - c, "use", lists)]
        g.m[key] = o; return o
class Cap(dict):                                    # stops a loop that never ends
    n = 0
    def __setitem__(s, k, v):
        s.n += 1
        if s.n > 400: raise uplc.Fail
I = lambda n: ("I", n)
CASES = [([1], 1), ([0, 1], 1), ([0, 0, 1, 0], 1), ([1, 0], 1), ([0, 0], 0), ([], 0)]
def runs(term, order, kty, atuse):
    """None unless it finds the first match everywhere; else run time (lovelace) of the shortest and of one extra step"""
    k = "(\\ " + " ".join("abc"[:len(kty)]) + " (\\ z z))" if kty else ID
    a = dict(P="[#equalsData [#iData 1]]", D="raw", L="[#unListData raw]", K=k, S="f"); cost = []
    f = f"[f {' '.join(a[x] for x in order)}]"
    t = uplc.parse(f"(\\ raw [(\\ f {f}) {term}])")
    for l, want in CASES:
        try: _, mem, cpu, st = uplc.evaluate(t, ("L", [I(x) for x in l]), Cap()); got = 1
        except (uplc.Fail, RecursionError): got = 0
        if got != want: return None
        if got: cost.append(mem * .0577 + cpu * .0000721)
    return cost[0], cost[1] - cost[0]
def usebits(order, kty):
    """bits of three uses beyond their lists and tests: the name, one app an argument, unListData at the use, the loop's name again.
    A hit's own work is the same everywhere; a continuation saves nothing by itself and costs its app."""
    return 3 * (V + 4 * len(order) + 15 * ("L" in order) + V * ("S" in order))
def main(slack):
    rows = {}; seen = 0
    selfs = [p for r in ("SDL", "SL", "SD", "SPDL", "SPL", "SPD", "SKPDL", "SKDL") for p in itertools.permutations(r)]
    for kty in ((None,) if len(sys.argv) > 3 else ((),  ("D",), ("L",), ("D", "L"), ("L", "D"))):
        ks = "K" if kty is not None else ""
        for S in selfs:
            if "K" in S and not ks: continue
            tops = [p for base in ("PD", "PL") for p in itertools.permutations(base + ks)]
            if "P" in S and "D" in S and "L" not in S or "P" in S and "L" in S and "D" not in S:
                if not ks or "K" in S: tops.append(S)                                  # no knot inside: the use passes the loop to itself
            g = Gen(S, kty)
            print("K", kty, "S", "".join(S), len(rows), file=sys.stderr, flush=True)
            for top in tops:
                atuse = "S" in top; best = 999
                for b in range(120, 286 - usebits(top, kty), 6):
                    l = g.goal(top, (), b, "loop" if atuse else "pre")
                    if l: best = min(l)[0]; break
                if best == 999: continue
                l = g.goal(top, (), best + slack, "loop" if atuse else "pre")
                for c, t in sorted(set(l)):
                    seen += 1; r = runs(t, top, kty, atuse)
                    if r: rows[t] = (c, 8 + c + usebits(top, kty), r, "".join(top), "".join(S), kty)
    print(seen, "terms tried,", len(rows), "work")
    best = {}
    for t, r in sorted(rows.items(), key=lambda x: x[1][1]): best.setdefault((r[1], r[2], r[3], r[4], r[5]), (t, r))
    rows = dict(best.values())
    out = sorted((5.5 * u + 3 * r[0] + 3 * .7 * r[1], c, u, r, top, S, k, t) for t, (c, u, r, top, S, k) in rows.items())
    print("score  def  total bits  first step  each step  use order  self order  hit gets | term")
    for i, (s, c, u, r, top, S, k, t) in enumerate(out[:int(sys.argv[2]) if len(sys.argv) > 2 else 40]):
        print(f"{s:7.0f} {c:4} {u:4}  {r[0]:6.0f} {r[1]:5.0f}  {top:5} {S:5} {'id' if k is None else 'k' + ''.join(k):4} | {t}")
if __name__ == "__main__": main(int(sys.argv[1]))
