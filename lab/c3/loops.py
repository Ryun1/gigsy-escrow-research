#!/usr/bin/env python3
"""loops.py FILE.src.. -o DIR: the same programs with their list loops called by case itself (0d26ba's find on the owner, 30 December):
  [g g LIST] with g = (\\ s l (case l (\\ x r BODY)))   becomes   (case LIST [g g]) with g = (\\ s x r BODY), and [s s r] inside it (case r [s s]).
An empty list still fails. Writes every mix of changed and unchanged loops, as DIR/NAME-loopN.src: check them, then use them as starts for moves.sh and climb.py."""
import copy, itertools, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R / "lab/c3"), str(R / "lab/r2"), str(R / "lab")]
import build, uplc
def has(x, v): return x == v if isinstance(x, str) else any(has(y, v) for y in x)
def nodes(x, p=()):
    yield p, x
    if isinstance(x, list):
        for i, y in enumerate(x): yield from nodes(y, p + (i,))
def calls(x, f, n, new):
    """every [f a1 .. an-1 LAST] in x becomes (case LAST [f a1 .. an-1]); None if f is used in another way"""
    if x == f: return None
    if isinstance(x, str): return x
    if x[0] == "APP" and x[1] == f:
        a = [f if y == f else calls(y, f, n, new) for y in x[2:]]
        if None in a or len(a) not in (n, n - 1): return None
        if len(a) == n: return ["case", a[-1], ["APP", f, *a[:-1]]]
        z = new(); return ["\\", z, ["case", z, ["APP", f, *a]]]
    o = [calls(y, f, n, new) for y in x]
    return None if None in o else o
def split(x):
    """a loop and what it's given: (how to put it back, name, body it's used in, function)"""
    if isinstance(x, list) and x[0] == "APP" and len(x) == 3 and isinstance(x[1], list) and x[1][0] == "\\" and len(x[1]) == 3: return "app", x[1][1], x[1][2], x[2]
    if isinstance(x, list) and x[0] == "let" and len(x) == 3 and len(x[1]) == 2: return "let", x[1][0], x[2], x[1][1]
def change(x, new):
    s = split(x)
    if not s: return None
    how, g, use, f = s
    if not (isinstance(f, list) and f[0] == "\\" and len(f) >= 4): return None
    *ps, l = f[1:-1]; b = f[-1]; me = ps[0]
    if not (isinstance(b, list) and b[0] == "case" and b[1] == l and len(b) == 3 and isinstance(b[2], list) and b[2][0] == "\\") or has(b[2], l): return None
    v, h = b[2][1:-1], b[2][-1]
    if len(v) == 1:                                             # the rest was left for the branches to take
        r = new()
        if not (isinstance(h, list) and h[0] == "case"): return None
        def give(y):
            if isinstance(y, list) and y[0] == "\\": return build_sub(y[-1], y[1], r) if len(y) == 3 else ["\\", *y[2:-1], build_sub(y[-1], y[1], r)]
            return [*y, r] if isinstance(y, list) and y[0] == "APP" else y if y == "error" else ["APP", y, r]
        h = ["case", h[1], *[give(y) for y in h[2:]]]; v = [v[0], r]
    n = len(ps) + 1; h = calls(h, me, n, new); use = calls(use, g, n, new)
    if h is None or use is None: return None
    f = ["\\", *ps, *v, h]; return ["APP", ["\\", g, use], f] if how == "app" else ["let", [g, f], use]
def build_sub(x, a, b): return b if x == a else x if isinstance(x, str) else [build_sub(y, a, b) for y in x]
def main(a):
    if "-o" not in a: sys.exit(__doc__)
    i = a.index("-o"); D = Path(a[i + 1]); D.mkdir(parents=True, exist_ok=True); n = [0]
    def new(): n[0] += 1; return f"w{n[0]}"
    for f in a[:i]:
        x = uplc.read(uplc.tokens(Path(f).read_text())); ps = [p for p, y in nodes(x) if change(copy.deepcopy(y), new)]; k = 0
        for m in itertools.product((1, 0), repeat=len(ps)):
            if not any(m): continue
            y = copy.deepcopy(x)
            for p, on in sorted(zip(ps, m), key=lambda t: -len(t[0])):
                if on:
                    z = change(copy.deepcopy(build.get(y, p)), new)
                    if z: y = build.put(y, p, z)
            t = build.text(y)
            try: uplc.parse(t)
            except Exception as e: print("bad", e); continue
            o = D / f"{Path(f).parent.name}-{Path(f).stem}-loop{k}.src"; o.write_text(t + "\n"); k += 1; print(o)
        if not ps: print(f"{f}: no loop of that kind")
if __name__ == "__main__": main(sys.argv[1:])
