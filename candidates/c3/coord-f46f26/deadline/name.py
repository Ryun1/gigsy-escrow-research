"""name.py: ramosn's trick on every escrow program we have: a forced builtin (or N = (\\ _ #headList), or the pair) bound once at the root. Prices with the engine on the two scored transactions; right or wrong isn't checked here."""
import sys, re, json, glob, itertools; from pathlib import Path; from multiprocessing import Pool
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R/"lab/c3"), str(R/"lab/r2"), str(R/"lab")]; sys.setrecursionlimit(100000)
import uplc, engine
from cases import *
import cases
d = json.loads((R/"lab/c3/work/escrow.json").read_text()); SC = [[engine.uncbor(bytes.fromhex(c)) if hasattr(engine, "uncbor") else cases.uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in d["rows"] if r["scored"]]
def price(t):
    b = uplc.bits(t); by = b // 8 + 1; f = engine.comp(t); s = 0
    for runs in SC:
        for c in runs:
            r = engine.run(f, c)
            if r is None: return None
            cpu, mem = 0, 0; m, u = r >> 60, r & engine.MEM - 1; s += m * .0577 + u * .0000721
    return s / len(SC), b
H = lambda n: ("force", ("builtin", n)); N = ("lam", H("headList"), "_")
def bind(t, x):
    n = [0]
    def go(t, dep):
        if t == x or (x[0] == "lam" and t[0] == "lam" and t[1] == x[1]): n[0] += 1; return ("var", dep, "H")
        k = t[0]
        if k == "lam": return ("lam", go(t[1], dep + 1), t[2])
        if k in ("force", "delay"): return (k, go(t[1], dep))
        if k == "app": return ("app", go(t[1], dep), go(t[2], dep))
        if k == "case": return ("case", go(t[1], dep), [go(b, dep) for b in t[2]])
        if k == "constr": return ("constr", t[1], [go(b, dep) for b in t[2]])
        return t
    b = go(t, 0); return ("app", ("lam", b, "H"), x) if n[0] > 1 else None
X = {"head": H("headList"), "tail": H("tailList"), "mk": H("mkCons"), "drop": H("dropList"), "N": N}
WAYS = [("head",), ("tail",), ("mk",), ("drop",), ("N",), ("N", "head"), ("head", "tail"), ("head", "mk"), ("N", "mk")]
def one(a):
    src, name = a; o = []
    try: t = uplc.parse(src)
    except Exception: return []
    p = price(t)
    if p is None: return []
    o.append((p, name, "as it is", src))
    for w in WAYS:
        u = t
        for x in w:
            u = u and bind(u, X[x])
        if u and (q := price(u)): o.append((q, name, "+".join(w), u))
    return o
if __name__ == "__main__":
    S = {}
    for f in [E for g in ("escrow/best-10[12]*.src", "x-c05188/e-*/*.src", "x-9ee18e/**/*.src", "coord-f46f26/rivals/*.src", "coord-f46f26/repair/two/*.src") for E in glob.glob(str(R/"candidates/c3"/g), recursive=True)]:
        s = "".join(l for l in open(f) if l[0] not in "#;")
        if "unMapData" in s and "UNSAFE" not in f and s not in S: S[s] = "/".join(f.split("/")[-2:])
    for f in ("d6-s", "d6-s2", "ab-s"):
        for i, l in enumerate(open(R/f"candidates/c3/coord-f46f26/repair/two/{f}.tsv")): S.setdefault(l.rstrip("\n").split("\t")[-1], f"{f}:{i}")
    with Pool(3) as P: A = [x for r in P.imap_unordered(one, S.items(), 20) for x in r]
    full = lambda p: 44 * (-(-(p[1] + 1) // 8) + 2) + p[0]
    print(len(S), "programs,", len(A), "priced"); c = [a for a in A if a[1] == "escrow/best-10174.src" and a[2] == "as it is"]; print("live:", full(c[0][0]) if c else None, c and c[0][0])
    A.sort(key=lambda a: full(a[0])); seen = {}
    for a in A:
        k = (round(full(a[0]), 1), a[0][1], a[2]); seen.setdefault(k, a)
    for k, a in list(seen.items())[:45]: print(k, a[1])
    out = R/"candidates/c3/coord-f46f26/deadline/named.tsv"; out.write_text("".join(f"{full(a[0]):.2f}\t{a[0][1]}\t{a[2]}\t{a[1]}\t{' '.join(a[3].split()) if isinstance(a[3], str) else uplc.text(a[3])}\n" for a in A if full(a[0]) < 10260))
