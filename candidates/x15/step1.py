"""step1.py MAX [data]: smallest E that separate good awards from bad ones, by how extra and the map are delivered. 'named' adds 4 bits for the binder."""
import sys, pickle; sys.path.insert(0, "candidates/x15"); from triple import *
MAX = int(sys.argv[1]); DATA = "data" in sys.argv
def md(m): return M(*[(p.a, p.b) for p in m]) if DATA else m
CAS = [(x == [] and len(m) == 1, x, m, g) for x in EXTRA for m in MAPS for g in RNG]; CAS.sort(key=lambda c: not c[0])
NAMES = ["fields", "tag", "w", "range", "more", "cr"]
def cs(named, nils):
    r = []
    for ok, x, m, g in CAS:
        sc = [[W] + x, 0, W, g, [INFO], [C(0, W), INFO]]
        r.append((ok, mkenv(([x] if named else []) + sc), ([] if named else [x]) + [md(m)] + [[]] * nils))
    return r
def run(named, nils, mx):
    sc = 6 + named; T = gen(sc); C = cs(named, nils); G = [c for c in C if c[0]]; B = [c for c in C if not c[0]]; out = []; n = 0
    seqs = [(b, t) for b in range(4, mx - 4 * named + 1) for t in T(b, 0, 0)]
    if DATA: A = gen(sc, atom=True); seqs += [(b, t) for b in range(27, 45) for t in A(b, 0, 1)]
    for b, t in seqs:
        n += 1
        try: f = comp(t)
        except engine.Unsupported: continue
        gs = []
        for _, e, a in G:
            v = spine(f, e, a)
            if v is None: break
            gs.append(v)
        else:
            gk = {key(v) for v in gs}; bad = []
            for _, e, a in B:
                v = spine(f, e, a); bad.append(v)
                if v is not None and key(v) in gk: break
            else: out.append((b + 4 * named, t, gs, bad, ("extra named, " if named else "extra waiting, ") + f"{nils} NILs"))
    return n, out
if __name__ == "__main__":
    allh = []
    for named in (0, 1):
        for nils in range(4):
            n, h = run(named, nils, MAX); allh += h
            print(f"{'extra named  ' if named else 'extra waiting'} {nils} NILs: {n} terms to {MAX} bits, {len(h)} separate good from bad", flush=True)
            for b, t, gs, bad, _ in sorted(h, key=lambda x: x[0])[:6]:
                print("    ", b, uplc.text(t, tuple(reversed((["extra"] if named else []) + NAMES)))[:150], "| good:", str(key(gs[0]))[:40], "| bad:", sorted({str(None if v is None else key(v))[:14] for v in bad})[:4])
