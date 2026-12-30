#!/usr/bin/env python3
"""export.py CONFIG OUTDIR [FILE..]: writes every --full transaction with the reference's answer, for a compiled evaluator, and FILEs as OUTDIR/seeds.tok.
OUTDIR/cases/SET.txt: a line "NODES GROUPS"; one line a node (I n | B hex | C tag kids.. | L kids.. | M key value ..), kids being earlier line numbers;
one line a transaction, listing the context node of each run. OUTDIR/cases/SET.want: 1 or 0 a transaction. OUTDIR/cases/real.tok: the reference.
Transactions holding an integer beyond 64 bits are left out: check.py covers them."""
import multiprocessing, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check, engine, gen
SETS = {"marker": ["piece of the transaction"], "grid": ["datum"], "redeem": ["redeemer"], "targeted": ["near misses"], "deco": ["dressed"], "fuzz": ["wild"], "extra": ["tokens", "amounts", "outputs", "not a spend", "impossible"],
        "samekey": ["credentials"], "ledger": ["inputs", "signers", "times"], "swap": ["crossed credentials"], "datumw": ["datum named as winner"]}
class Wide(Exception): pass
def write(d, name, groups, want):
    T = {}; O = []; G = []; W = []; wide = 0
    def it(d):
        k, v = d.k, d.v
        if k == "I":
            if not -(1 << 63) <= v < 1 << 63: raise Wide
            key = (k, v)
        elif k == "B": key = (k, v)
        elif k == "C": key = (k, v[0], *[it(x) for x in v[1]])
        elif k == "L": key = (k, *[it(x) for x in v])
        else: key = (k, *[y for a, b in v for y in (it(a), it(b))])
        i = T.get(key)
        if i is None: i = T[key] = len(O); O.append(key)
        return i
    for runs, w in zip(groups, want):
        try: G.append([it(c) for c in runs]); W.append(w)
        except Wide: wide += 1
    with open(d / f"{name}.txt", "w") as f:
        f.write(f"{len(O)} {len(G)}\n")
        for k in O: f.write(f"B {k[1].hex()}\n" if k[0] == "B" else " ".join(map(str, k)) + "\n")
        for g in G: f.write(" ".join(map(str, g)) + "\n")
    (d / f"{name}.want").write_text("".join(f"{int(w)}\n" for w in W)); return name, len(G), sum(W), wide
def tokens(t):
    """prefix tokens; names are the source's, with a number"""
    n = [0]; r = []
    def go(t, env):
        k = t[0]
        if k == "var": r.extend(("v", env[-1 - t[1]]))
        elif k == "lam":
            n[0] += 1; x = {"f0": "fz", "f1": "fo"}.get(t[2], "".join(c for c in t[2] if c.isalpha()) or "u") + f"_{n[0]}"; r.extend(("l", x)); go(t[1], env + [x])
        elif k == "app": r.append("a"); go(t[1], env); go(t[2], env)
        elif k == "force":
            u = t; m = 0
            while u[0] == "force": u = u[1]; m += 1
            if u[0] == "builtin":
                if m != engine.FORCES.get(u[1], 0): raise ValueError(f"{u[1]} with {m} forces")
                r.extend(("b", u[1]))
            else: r.append("f"); go(t[1], env)
        elif k == "delay": r.append("z"); go(t[1], env)
        elif k == "builtin":
            if engine.FORCES.get(t[1], 0): raise ValueError(f"{t[1]} without its forces")
            r.extend(("b", t[1]))
        elif k == "error": r.append("e")
        elif k == "case":
            r.extend(("c", str(len(t[2])))); go(t[1], env)
            for b in t[2]: go(b, env)
        elif k == "constr":
            r.extend(("s", str(t[1]), str(len(t[2]))))
            for b in t[2]: go(b, env)
        else:
            y, v = t[1], t[2]
            if y == "data":
                if engine.constant(y, v).key != ("C", 1): raise ValueError("a Data constant other than Constr 1 []")
                r.append("kd")
            elif y == ("list", "data") and not v or y == "list" and not v: r.append("kn")
            elif y in ("int", "bytes", "unit", "bool"): r.extend(dict(int=["ki", str(v)], bytes=["ky", "x" + (v.hex() if y == "bytes" else "")], unit=["ku"], bool=["kt" if v else "kf"])[y])
            else: raise ValueError(f"a constant of type {y}")
    go(t, []); return " ".join(r)
def one(job):
    d, name, S, ans = job; s = [x for x in S if x.name in SETS[name]]; return write(d, name, (x.case(i).runs() for x in s for i in range(x.full)), (w for x in s for w in ans[x.name][:x.full]))
def main(a):
    if len(a) < 2: sys.exit(__doc__)
    cfg = gen.load_config(a[0]); d = Path(a[1]) / "cases"; d.mkdir(parents=True, exist_ok=True); (d.parent / "found").mkdir(exist_ok=True); ref = gen.reference(cfg); S, ans, _ = check.compare(cfg, ref, [], True)
    for n, spec in (("awards", cfg.PRICED), ("refunds", cfg.REFUNDS)): g = [t.runs() for t in gen.priced_all(cfg, spec)]; print(*write(d, n, g, [ref.answer(r) == 1 for r in g]))
    names = list(SETS)
    global JOB
    JOB = lambda n: one((d, n, S, ans))
    with multiprocessing.get_context("fork").Pool(check.JOBS) as p:
        for r in p.imap_unordered(call, names): print("%s: %d transactions, %d allowed, %d left out (integers over 64 bits)" % r, flush=True)
    try: (d / "real.tok").write_text(tokens(ref.term) + "\n")
    except ValueError as e: (d / "real.tok").write_text("e\n"); print(f"the reference itself can't be written as tokens ({e}); the .want files still hold its answers")
    if a[2:]: (d.parent / "seeds.tok").write_text("".join(tokens(engine.Program(f).term) + "\n" for f in a[2:])); print(f"{len(a) - 2} programs in {d.parent / 'seeds.tok'}")
def call(n): return JOB(n)
if __name__ == "__main__": main(sys.argv[1:])
