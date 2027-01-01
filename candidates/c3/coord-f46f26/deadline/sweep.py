"""sweep.py FILE.src..: escrow programs against the organiser's contract on odd deadlines (0, 1, below 0, huge) with every kind of redeemer, one to three redeemers, start, winner, payment and signer.
--add: also puts the contexts into lab/c3/work/escrow.cases (once)."""
import sys, os, itertools; from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path.insert(0, str(R / "candidates/c3/coord-f46f26/find-10174/red")); args = [a for a in sys.argv[1:] if a[:2] != "--"]; add = "--add" in sys.argv; sys.argv = sys.argv[:1]
import attack as A, engine, tohex, inspect
Wq = A.addr(A.key(A.Q), A.stakes[1]); C, I, B = A.C, A.I, A.B; mint = (C(0, B(A.S)), I(0)); wd = (C(2, A.scr(A.S)), I(0)); two = (C(1, A.ref(200)), C(1))
X = []
for dl in (-2**70, -1, 0, 1, 2, A.T, 2**62, 2**70):
    for st in {None, 0, 1, A.T, max(dl, 0), max(dl, 0) + 1}:
        for oth in ((), (mint,), (wd,), (two,), (mint, wd)):
            for w in (Wq, A.addr(A.key(A.P), A.stakes[1]), A.addr(A.scr(A.S))):
                for red in (C(0, w), C(1), C(0), C(2), C(1, w), C(2, w), C(0, w, I(0)), C(0, w, C(0)), C(3)):
                    if len(red.v[1]) == 0 and w is not Wq: continue
                    for outs in ((A.out(w, A.V0),), ()):
                        if not outs and red != C(0, w): continue
                        X.append(A.ctx(red, dat=A.datum(t=dl), others=oth, outs=outs, r=A.rng(st), late=1 if two in oth else 0))
    X += [A.ctx(r, dat=A.datum(t=dl), outs=(A.out(Wq, A.V0),), signers=s, others=o, r=A.rng(A.T)) for r in (C(0, Wq), C(1)) for s in ((), (A.X,), (A.X, A.P)) for o in ((), (mint,))]
print(len(X), "contexts, rule accepts", sum(map(A.rule, X)))
def ok(r): assert r != -1; return r is not None          # its cost when it passes, None when it fails, -1 over budget
def cases_add(X, W):
    f = R / "lab/c3/work/escrow.cases"; ls = f.read_text().splitlines(); n, g, k = map(int, ls[0].split()); N = ls[1:1 + n]; G = ls[1 + n:1 + n + g]; at = {x: i for i, x in enumerate(N)}
    def put(key):
        if key not in at: at[key] = len(N); N.append(key)
        return at[key]
    def go(d):
        if d.k == "I": return put(f"I {d.v}")
        if d.k == "B": return put("B " + d.v.hex())
        if d.k == "C": return put(" ".join(["C", str(d.v[0]), *[str(go(x)) for x in d.v[1]]]))
        if d.k == "L": return put(" ".join(["L", *[str(go(x)) for x in d.v]]))
        return put(" ".join(["M", *[str(go(y)) for x in d.v for y in x]]))
    have = set(G); new = [r for c, w in zip(X, W) if (r := f"{int(w)} {go(c)}") not in have]; new = list(dict.fromkeys(new)); t = f.with_suffix(".new")
    t.write_text(f"{len(N)} {g + len(new)} {k}\n" + "\n".join(N) + "\n" + "\n".join(G + new) + "\n"); os.replace(t, f); print("cases", g, "to", g + len(new))
if __name__ == "__main__":
    sys.setrecursionlimit(100000); ref = engine.Program(A.REF); W = [ok(A.ans(ref, c)) for c in X]; print("theirs accepts", sum(W), "; rule and theirs differ on", sum(a != A.rule(c) for a, c in zip(W, X)))
    for a in args:
        p = A.program('\n'.join(l for l in Path(a).read_text().split('\n') if l[:1] != '#')); O = [ok(A.ans(p, c)) for c in X]; bad = [i for i in range(len(X)) if O[i] != W[i]]; print(Path(a).name, len(bad), "differences: lets out", sum(O[i] for i in bad), "refuses", sum(W[i] for i in bad))
    if add: k = [i for i, c in enumerate(X) if abs(c.v[1][2].v[1][1].v[1][0].v[1][1].v) < 2**63]; cases_add([X[i] for i in k], [W[i] for i in k])
