"""gate.py EXTRA_BITS: snap5 only. The award's fields case is wrapped: G[ case fields (\\ w (case BAD E)) ] applied to the map (and 0 to 3 NILs), E applied to extra. Bits of G + E over #tailList's 15."""
import sys, time; sys.path.insert(0, "candidates/x15"); from triple import *
XB = int(sys.argv[1]); TOT = 15 + XB; t0 = time.time(); CR = [C(0, W), INFO]
fin = lambda v: v.__class__ in (list, tuple) and not v                 # S = case X error unit
EE = gen(6); cls = {}; n = 0
for b in range(4, TOT + 1):
    for t in EE(b, 0, 0):
        n += 1; f = comp(t); vs = [spine(f, mkenv([[W] + x, 0, W, RNG[0], [INFO], CR]), [x]) for x in EXTRA]
        if vs[0] is None: continue
        ks = tuple(None if v is None else key(v) for v in vs)
        if ks[0] in ks[1:]: continue
        cls.setdefault(ks if ks[0][0] != "f" else ("f", b, str(t)), (b, t, vs))
E1 = sorted(cls.values(), key=lambda x: x[0]); print(f"E: {n} terms to {TOT} bits, {len(E1)} kinds that separate extra = [] [{time.time() - t0:.0f}s]", flush=True)
GG = gen(5, hole=True); res = []; nG = 0; lo = E1[0][0] if E1 else 99; GOODM = [m for m in MAPS if len(m) == 1]; BADM = [m for m in MAPS if len(m) > 1]
for b in range(0, TOT - lo + 1):
    for t in GG(b, 0, 1):
        nG += 1; f = comp(t)
        for eb, et, vs in E1:
            if b + eb > TOT: break
            def e(i, x): return mkenv([[W] + x, 0, RNG[0], [INFO], CR, vs[i]])
            for nils in range(4):
                T_ = [[]] * nils
                if not fin(spine(f, e(0, []), [GOODM[0]] + T_)): continue
                if all(fin(spine(f, e(0, []), [m] + T_)) for m in GOODM) and not any(fin(spine(f, e(i, x), [m] + T_)) for i, x in enumerate(EXTRA) if vs[i] is not None for m in MAPS if x or len(m) > 1): res.append((b + eb - 15, nils, et, t))
print(f"G: {nG} contexts to {TOT - lo} bits; {len(res)} answers [{time.time() - t0:.0f}s]")
for x, nils, et, t in sorted(res, key=lambda r: r[0])[:8]: print(f"  +{x} {nils} NIL | E", uplc.text(et, ("cr", "more", "range", "w", "tag", "fields")), "| G", uplc.text(t, ("X", "cr", "more", "range", "tag", "fields")))
