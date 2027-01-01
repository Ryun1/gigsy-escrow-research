"""Every helper that takes "what comes next" (k) and the thing on top of the stack, up to MAX bits, by what it leaves on the stack.
Paths: f = a record's fields, d = its fields after dropping as many as its tag, g = the tag, h = head, t = tail; y = the list that lay right behind x (all our second stack items are lists)."""
import heapq, itertools, sys
nm = lambda p: p + "_"
def ty(p, kind): return {"f": "list", "t": "list", "d": "list", "g": "tag", "h": "any", "x": kind, "y": "list"}[p[-1]]
def make(kind, MAX):
    """kind 'rec' or 'list': {(is y taken, pushed paths): (bits, text)}"""
    out = {}; n = itertools.count(); q = [(4, 0, (frozenset(), ("x", "y")), "%s")]; seen = {}
    while q:
        c, _, (env, st), txt = heapq.heappop(q)
        if c > MAX: break
        if seen.get((env, st), 999) <= c: continue
        seen[env, st] = c
        rest, eat = (st[:-1], 0) if st and st[-1] == "y" else (st, 1)      # end: k, with up to three named values in front of what waits
        if "x" not in rest:
            for m in range(4):
                if c + 12 + 16 * m > MAX: break
                for a in itertools.permutations(sorted(p for p in env if p[-1] != "g" and p != "x"), m):
                    e = (eat, a + rest); b = c + 12 + 16 * m
                    if e[1] and b < out.get(e, (999,))[0]: out[e] = (b, txt.replace("%s", "k" if not m else "[k " + " ".join(map(nm, a)) + "]"))
        def go(cost, t, e2, s2):
            if c + cost + 12 <= MAX and len(s2) < 8: heapq.heappush(q, (c + cost, next(n), (e2, s2), txt.replace("%s", t)))
        if st:
            p = st[0]; go(4, f"(\\ {nm(p)} %s)", env | {p}, st[1:])
            if ty(p, kind) in ("rec", "any"): go(16, "[O %s]", env, (p + "fh", p + "ft") + st[1:])
        for v in env:
            w = nm(v); T = ty(v, kind)
            if T in ("rec", "any"):
                go(33, f"(case [#unConstrData {w}] %s)", env, (v + "g", v + "f") + st)
                go(54, f"(case (case [#unConstrData {w}] #dropList) %s)", env, (v + "dh", v + "dt") + st)
                go(32, f"[O %s {w}]", env, (v + "fh", v + "ft") + st)
            if T == "list":
                go(18, f"(case {w} %s)", env, (v + "h", v + "t") + st)
                go(37, f"(case [#tailList {w}] %s)", env, (v + "th", v + "tt") + st)
    return {e: (b, "(\\ k " + t + ")") for e, (b, t) in out.items()}
if __name__ == "__main__":
    for M in map(int, sys.argv[1:]):
        for kind in ("rec", "list"):
            r = make(kind, M); print(kind, M, len(r))
    for e, (b, t) in sorted(r.items(), key=lambda z: z[1][0])[:14]: print("  ", b, e, t)
