"""extra_field.py FILE.src..: redeemers with every tag 0-4 and an extra field (datum, no datum, hash datum, the winner again ..), against payments whose datum and address match that shape; theirs decides."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path.insert(0, str(R / "candidates/c3/coord-f46f26/find-10174/red")); args = sys.argv[1:]; sys.argv = sys.argv[:1]
import attack as A, engine
C, I, B = A.C, A.I, A.B; ex = [C(0), C(1, B(b"\x11" * 32)), C(2, A.datum()), C(2, C(0)), A.datum(), A.NONE, I(0), B(A.Q)]; X = []
for cr in (A.key(A.Q), A.scr(A.S), A.key(A.P), A.scr(A.OWN)):
    for st in A.stakes[:3]:
        w = A.addr(cr, st)
        for tag in range(5):
            for more in [()] + [(e,) for e in ex] + [(e, C(0)) for e in ex[:3]]:
                for od in (C(0), C(1, B(b"\x11" * 32)), C(2, A.datum()), C(2, C(0))):
                    for ow in (w, C(1, *w.v[1]), C(2, *w.v[1])):
                        X.append(A.ctx(C(tag, w, *more), outs=(A.out(ow, A.V0, od),), r=A.rng(A.T + 1)))
ok = lambda p, c: A.ans(p, c) not in (None, -1); ref = engine.Program(A.REF); W = [ok(ref, c) for c in X]; print(len(X), "contexts, theirs accepts", sum(W))
for a in args:
    p = A.program("\n".join(l for l in Path(a).read_text().split("\n") if l[:1] != "#")); O = [ok(p, c) for c in X]; print(Path(a).name, "lets out", sum(o and not w for o, w in zip(O, W)), "refuses", sum(w and not o for o, w in zip(O, W)))
