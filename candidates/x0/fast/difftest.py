"""difftest.py SEED N: does the fast evaluator give the kit engine's verdict on every single run? N real programs from candidates/ and one or two random mutants of each."""
import os, random, re, subprocess, sys, tempfile, time
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent; R0 = HERE.parents[2]; os.chdir(R0); sys.path[:0] = [str(HERE), "lab/r2", "lab", "candidates/x10"]
import engine, gen, tok, uplc, fast_known as fk
from tx import *
import witness
seed, N = int(sys.argv[1]), int(sys.argv[2]); R = random.Random(seed); cfg = gen.load_config("round2"); O = []; T = {}
def it(d):
    k, v = d.k, d.v
    key = (k, v) if k in "IB" else ("C", v[0], *map(it, v[1])) if k == "C" else ("L", *map(it, v)) if k == "L" else ("M", *[y for a, b in v for y in (it(a), it(b))])
    if key not in T: T[key] = len(O); O.append(key)
    return T[key]
G = []; S = [s for s in gen.suites(cfg) if s.name != "impossible"]
for i in range(16): G.append(S[0].case(i).runs())
for t in [*witness.W.values(), *witness.T.values()]: G.append(t.runs())
for s in S[1:]:
    for _ in range(3): G.append(s.case(R.randrange(min(s.full, 4000))).runs())
ctx = {it(c): c for runs in G for c in runs}; tmp = Path(tempfile.mkdtemp()); big = sorted({k[1] for k in O if k[0] == "I" and abs(k[1]) > 2**62}); m = {}
for i, b in enumerate([b for b in big if b > 0]): m[b] = 2**62 + (i + 1) * 2**40
for i, b in enumerate([b for b in reversed(big) if b < 0]): m[b] = -2**62 - (i + 1) * 2**40
with open(tmp / "cases", "w") as o:
    o.write(f"{len(O)} {len(G)}\n")
    for k in O: o.write(k[0] + " " + (k[1].hex() if k[0] == "B" else str(m.get(k[1], k[1])) if k[0] == "I" else " ".join(map(str, k[1:]))) + "\n")
    for g in G: o.write("0 " + " ".join(str(it(c)) for c in g) + "\n")
def kids(t):
    k = t[0]
    return [1] if k == "lam" else [1, 2] if k == "app" else [(1,)] + [(2, i) for i in range(len(t[2]))] if k == "case" else [(2, i) for i in range(len(t[2]))] if k == "constr" else []
def sub(t, p): return sub(t[p[0]] if len(p) == 1 else t[p[0]][p[1]], ()) if p else t
def get(t, path):
    for p in path: t = t[p] if isinstance(p, int) else t[p[0]] if len(p) == 1 else t[p[0]][p[1]]
    return t
def put(t, path, x):
    if not path: return x
    p, l = path[0], list(t)
    if isinstance(p, int): l[p] = put(l[p], path[1:], x)
    elif len(p) == 1: l[p[0]] = put(l[p[0]], path[1:], x)
    else: b = list(l[2]); b[p[1]] = put(b[p[1]], path[1:], x); l[2] = b
    return tuple(l)
def paths(t, at=()):
    yield at
    for p in kids(t): yield from paths(get(t, (p,)), at + (p,))
def depth(t, path):
    n = 0
    for i in range(len(path)): n += get(t, path[:i])[0] == "lam"
    return n
def shift(t, d, c=0):
    k = t[0]
    if k == "var": return ("var", t[1] + d) if t[1] >= c else t
    for p in kids(t): t = put(t, (p,), shift(get(t, (p,)), d, c + (k == "lam")))
    return t
def mutate(t):
    ps = list(paths(t)); p = R.choice(ps); d = depth(t, p); x = get(t, p); how = R.randrange(6)
    v = lambda: ("var", R.randrange(d)) if d else ("error",)
    if how == 0: y = v()
    elif how == 1: q = R.choice(ps); y = get(t, q); y = y if depth(t, q) == d else v()
    elif how == 2 and x[0] == "case" and len(x[2]) > 1: b = list(x[2]); R.shuffle(b); y = ("case", x[1], b)
    elif how == 3 and x[0] == "app": y = ("app", x[2], x[1])
    elif how == 4: n = R.choice([2, 2, 3, 4]); j = R.randrange(n); a = [v() for _ in range(n)]; a[j] = x; f = ("var", n - 1 - j); 
    else: tg = R.choice([0, 1]); a = [x, v()]; y = ("constr", tg, a)
    if how == 4:
        for _ in range(n): f = ("lam", f)
        y = ("case", ("constr", 0, a), [f])          # hands x and other values over at once: must mean the same as x when they evaluate
    return put(t, p, y)
fs = [f for f in Path("candidates").rglob("*.src") if "x0/fast" not in str(f)]; R.shuffle(fs); multi = [f for f in fs if re.search(r"constr \d+ \S+ ", f.read_text(errors="ignore"))]; P = []; why = Counter()
for f in multi[:60] + fs:
    if len(P) >= 3 * N: break
    try: t = uplc.parse(f.read_text()); fk.check(tok.tok(t))
    except Exception as e: why[str(e)[:40]] += 1; continue
    for name, u in ((str(f), t), (f"{f} mutant", mutate(t)), (f"{f} mutant of mutant", mutate(mutate(t)))): P.append((name, u))
(tmp / "p.tok").write_text("\n".join(" ".join(tok.tok(u)) for _, u in P) + "\n")
t0 = time.time(); r = subprocess.run([os.environ.get("FAST_BIN", str(HERE / "refill")), str(tmp / "cases"), str(tmp / "p.tok"), "--verdicts"], capture_output=True, text=True); L = r.stdout.splitlines()
print(f"{len(P)} programs, {len(ctx)} runs each, fast side {time.time() - t0:.1f}s, skipped {dict(why.most_common(3))}", "" if len(L) == len(P) else f"ONLY {len(L)} LINES {r.stderr[-200:]}")
bad = n = passes = over = 0; ms = 0
for (name, u), line in zip(P, L):
    try: g = engine.comp(u)
    except Exception as e: print("engine can't take", name, e); continue
    ms += "s" in tok.tok(u) and fk.multi(tok.tok(u)); d = []
    for w in line.split():
        c, y = w.split(":"); n += 1
        try: k = engine.run(g, ctx[int(c)]) is not None
        except engine.Over: over += 1; k = False
        passes += k
        if k != (y == "1"): d.append((int(c), k, y))
    if d: bad += 1; print(f"DIFFERS {name}: {len(d)} runs, first kit {d[0][1]} fast {d[0][2]}\n   {uplc.text(u)[:1500]}") if bad < 6 else None
print(f"{n} verdicts compared ({passes} passing, {over} stopped by the kit), {ms} programs with a multi-field constr: {bad} programs differ, {time.time() - t0:.0f}s")
