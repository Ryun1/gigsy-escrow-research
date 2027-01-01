"""Every order of opening for the escrow, by a shortest-path search over (what is named, what still waits on the stack).
Naming and throwing away cost the same (4), so a popped value is always named. The rest of the program is best-10174's, with each fetched value written the shortest way from what is named.
Helpers can be switched on: each costs its definition. python plan.py [slack bits] """
import heapq, sys, itertools, time
from pathlib import Path
sys.path[:0] = ["/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions"]
import price as P
F = {"ctx": ["txd", "red", "info"], "txd": ["ins", "refs", "outs", "fee", "mint", "certs", "wd", "time", "sig", "rds", "x10"], "info": ["own", "some"], "some": ["dat"],
     "dat": ["cre", "d"], "time": ["low", "upp"], "low": ["bnd", "clo"], "bnd": ["start"]}
TAG = {r: 0 for r in F}; TAG["info"] = 1; TAG["bnd"] = 1
PAR = {c: (r, i) for r, cs in F.items() for i, c in enumerate(cs)}
def nm(n): return n if isinstance(n, str) else f"{n[0]}_{n[1]}"
def through(n):
    """every name a value can be reached from"""
    out = {n}; 
    while True:
        r, i = PAR[n] if isinstance(n, str) else n
        out |= {r} | {(r, j) for j in range(i + 1)}
        if r not in PAR: return out
        n = r
WANT = ["cre", "own", "ins", "outs", ("low", 1), ("dat", 1), "start", ("txd", 8), "tag", "fs"]
WAY = {n: through(n) if n not in ("tag", "fs") else through("red") | {n} for n in WANT}
def tidy(env):
    """only names that something still wanted could be reached from"""
    keep = set()
    for n in WANT:
        if n in env: keep.add(n)
        else: keep |= WAY[n] & env
    if ("txd", 8) in env or "sig" in env: keep |= env & {"sig", ("txd", 9)}
    return frozenset(keep)
ACC = {}
def access(env, H):
    k = (env, H)
    if k not in ACC: ACC[k] = Access(env, H)
    return ACC[k]
class Access:
    """the shortest text for a value from the named ones"""
    def __init__(s, env, H): s.env, s.H, s.m = env, H, {}
    def N(s): return (12, "N") if "N" in s.H else (19, "(\\ _ #headList)")
    def get(s, n):
        if n in s.m: return s.m[n]
        s.m[n] = (10**6, None); s.m[n] = r = s._get(n); return r
    def _get(s, n):
        if n in s.env: return (12, nm(n))
        o = []; add = lambda c, f, *xs: o.append((c + sum(x[0] for x in xs), f(*[x[1] for x in xs]))) if all(x[1] for x in xs) else None
        Nb, Nt = s.N()
        if isinstance(n, str):
            if n not in PAR: return (10**6, None)
            r, i = PAR[n]
            add(19, lambda l: f"[#headList {l}]", s.get((r, i)))
            if i: add(6 + Nb, lambda l: f"(case {l} {Nt})", s.get((r, i - 1)))
            if i == 0: add(21 + Nb, lambda x: f"(case [#unConstrData {x}] {Nt})", s.get(r))
            if i == 0 and s.H & {"F", "FO"}: add(16, lambda x: f"[{'F' if 'F' in s.H else 'FO'} {x}]", s.get(r))
            if i == 1 and s.H & {"O"}: add(20 + Nb, lambda x: f"[O {Nt} {x}]", s.get(r))
        else:
            r, i = n
            if i > len(F[r]): return (10**6, None)
            if i: add(19, lambda l: f"[#tailList {l}]", s.get((r, i - 1)))
            if i > 1: add(25, lambda l: f"(case {l} (\\ _ #tailList))", s.get((r, i - 2)))
            for k in range(2, i + 1): add(41, lambda l: f"[#dropList {k} {l}]", s.get((r, i - k)))
            x = s.get(r)
            if i == TAG[r]: add(36, lambda x: f"(case [#unConstrData {x}] #dropList)", x)
            if i == 0: add(38, lambda x: f"[#sndPair [#unConstrData {x}]]", x)
            if i == TAG[r] and "R" in s.H: add(16, lambda x: f"[R {x}]", x)
            if i == 0 and "RS" in s.H: add(16, lambda x: f"[RS {x}]", x)
            if n == ("low", 1) and "clo" in s.env: add(35, lambda x: f"[#mkCons {x} ex]", (12, "clo"))
            if i == 1: add(40, lambda x: f"(case [#unConstrData {x}] (\\ _ #tailList))", x)
            if i > 1: add(62, lambda x: f"(case [#unConstrData {x}] (\\ _ [#dropList {i}]))", x)
        return min(o, key=lambda t: t[0]) if o else (10**6, None)
OPEN = "(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
DEFS = {"O": OPEN, "Od": "(\\ k x (case (case [#unConstrData x] #dropList) k))", "Os": "(\\ k x (case [#sndPair [#unConstrData x]] k))", "N": "(\\ _ #headList)",
        "D": "(\\ k [O [O k]])", "E": "(\\ k l (case l [O [O k]]))", "M": "(\\ k l (case l [O k]))", "C": "(\\ k l (case l k))",
        "J": "(\\ k x (case [#unConstrData x] (\\ _ fs (case fs (\\ h t (case t [k h]))))))", "L": "(\\ k l (case l (\\ x (case [#unConstrData x] (\\ _ k)))))",
        "U": "(\\ k x (case [#unConstrData x] (\\ _ k)))", "G": "(\\ k x (case [#unConstrData x] (\\ _ fs [k [#headList fs]])))", "Q": "(\\ k x (case [#unConstrData x] k))",
        "F": "(\\ x (case [#unConstrData x] (\\ _ #headList)))", "R": "(\\ x (case [#unConstrData x] #dropList))", "RS": "(\\ x [#sndPair [#unConstrData x]])", "FO": "[O (\\ h _ h)]", "OS": "(\\ k x _ [O k x])", "T": "(\\ k [O [O [O k]]])", "LL": "(\\ k [L [L k]])", "ML": "(\\ k [M k])", "MO": "(\\ k l (case l [O k]))"}
rec = lambda n: isinstance(n, str) and n in F and n != "bnd"
def ops(env, st, H):
    """(cost, text with %s for what comes next, new stack)"""
    out = []; A = access(env, H); top = st[0] if st else None; rest = st[1:]
    if st: out.append((4, f"(\\ {nm(top)} %s)", env | {top}, rest))
    Ot = "O" if "O" in H else "Od" if "Od" in H else "Os" if "Os" in H else None; base = lambda r: TAG[r] if Ot == "Od" else 0
    def opened(r):
        b = base(r); return (F[r][b], (r, b + 1)) if b < len(F[r]) else None
    def deep(n, k, need=rec):
        s = (n,)
        for _ in range(k):
            if not rec(s[0]): return None
            s = opened(s[0]) + s[1:]
        return s
    def helper(h, take, give):          # take: "rec" or "list"; give(top) -> pushed values or None
        if h not in H: return
        if top is not None and (rec(top) if take == "rec" else not isinstance(top, str) and top[1] < len(F[top[0]])):
            g = give(top)
            if g: out.append((16, f"[{h} %s]", env, g + rest))
        pool = [r for r in F if rec(r)] if take == "rec" else [(r, i) for r in F for i in range(len(F[r]))]
        for n in (() if st else pool):      # a value written out is opened only on an empty stack: popping first costs the same
            c, t = A.get(n)
            if t and c < 90 and n not in seen_open.get(None, ()):
                g = give(n)
                if g: out.append((20 + c, f"[{h} %s {t}]", env, g + st))
    seen_open = {}
    if Ot: helper(Ot, "rec", lambda r: opened(r))
    helper("D", "rec", lambda r: deep(r, 2)); helper("T", "rec", lambda r: deep(r, 3))
    child = lambda l: F[l[0]][l[1]]
    helper("E", "list", lambda l: (lambda s: s and s + ((l[0], l[1] + 1),))(deep(child(l), 2)))
    helper("M", "list", lambda l: (lambda s: s and s + ((l[0], l[1] + 1),))(deep(child(l), 1)))
    helper("C", "list", lambda l: (child(l), (l[0], l[1] + 1)))
    helper("J", "rec", lambda r: (F[r][0], F[r][1], (r, 2)) if len(F[r]) > 1 else None)
    helper("U", "rec", lambda r: ((r, 0),))
    helper("G", "rec", lambda r: (F[r][0],))
    helper("Q", "rec", lambda r: ("_tag", (r, 0)))
    helper("L", "list", lambda l: ((child(l), 0), (l[0], l[1] + 1)) if rec(child(l)) else None)
    if "OS" in H and len(st) > 1 and rec(top): out.append((16, "[OS %s]", env, opened(top) + st[2:]))
    if st: return out
    # by hand
    c, t = A.get("red")
    if t and "tag" not in env: out.append((21 + c, f"(case [#unConstrData {t}] %s)", env, ("tag", "fs") + st))
    for r in F:
        if not rec(r): continue
        c, t = A.get(r)
        if t and c < 60 and (r, 0) not in env: out.append((21 + c, f"(case [#unConstrData {t}] %s)", env, ("_tag", (r, 0)) + st))
        for i in range(len(F[r])):
            c, t = A.get((r, i))
            if t and c < 80 and not (F[r][i] in env and (r, i + 1) in env): out.append((6 + c, f"(case {t} %s)", env, (F[r][i], (r, i + 1)) + st))
    for n in ("cre", "own", "outs", "ins", "d", "time", "info", "some", "dat", "low", "bnd", "txd"):    # named by a let
        c, t = A.get(n)
        if t and n not in env and c < 60: out.append((4 + c, f"[%s {t}]", env, (n,) + st))
    return out
NAMES = "p N F FO R RS O Od Os D T E M C J U Q G L OS W cre own ins x".split()
SZ = {}
def size(v, H):
    if v not in SZ:
        import re
        free = sorted(set(re.findall(r"[A-Za-z_][\w]*", re.sub(r"#\w+", "", v))) - {"case", "constr", "false", "true", "unit", "error", "nil"}); SZ[v] = uplc.bits(uplc.parse(f"(\\ {' '.join(free)} {v})")) - 4 * len(free)
    return SZ[v]
def final(env, H):
    if not {"tag", "fs"} <= env: return None
    A = access(env, H); g = A.get; c = 0; T = {}
    for n in ("cre", "own", "ins", "outs", ("low", 1), ("dat", 1), "start"):
        x = g(n)
        if not x[1]: return None
        T[nm(n)] = x[1]; c += x[0] * (2 if n == "cre" else 1)
    a, b, s = g(("txd", 8)), g("sig"), g(("txd", 9)); W = f"[W [#equalsData {T['cre']}]"
    S = [(6 + a[0], f"(case {a[1]} {W}])")] if a[1] else []
    if b[1] and s[1]: S.append((8 + b[0] + s[0], f"{W} {b[1]} {s[1]}]"))
    if not S: return None
    S = min(S); c += S[0]; Nb, N = A.N()
    own, ins = T['own'], T['ins']; eq = lambda t: f"(case [#equalsData r {own}] false (constr 1 {t}))"; TL = "(\\ _ #tailList)"
    tests = {"O": f"[O (\\ r res {eq('res')})]", "Os": f"[Os (\\ r res {eq('res')})]", "Od": f"[Od (\\ r res {eq('res')})]", "U": f"[U (\\ l (case l (\\ r res {eq('res')})))]", "Q": f"[Q (\\ _ l (case l (\\ r res {eq('res')})))]",
             "hand": f"(\\ x (case [#unConstrData x] (\\ _ l (case l (\\ r res {eq('res')})))))"}
    outs = {"O": lambda X: f"[O {N} {X}]", "Os": lambda X: f"[Os {N} {X}]", "Od": lambda X: f"[Od {N} {X}]", "J": lambda X: f"[J (\\ _ v _ v) {X}]", "U": lambda X: f"[#headList [U #tailList {X}]]", "Q": lambda X: f"[#headList [Q {TL} {X}]]",
            "R": lambda X: f"(case [R {X}] {N})", "RS": lambda X: f"(case [RS {X}] {N})", "hand": lambda X: f"[#headList (case [#unConstrData {X}] {TL})]"}
    vals = [outs[o](f"[W {tests[t]} {ins}]") for t in tests for o in outs if (t in H or t == "hand") and (o in H or o == "hand")]
    if "J" in H: vals += [f"[W [J (\\ r out _ {eq(f'(case [#unConstrData out] {TL})')})] {ins}]", f"[W [J (\\ r out _ {eq(f'[U #tailList out]')})] {ins}]" if "U" in H else "(" * 3000]
    val = min((v for v in vals if v[0] != "(" or v[1] != "("), key=lambda v: size(v, H)); cred = f"(case [#unConstrData w] {N})"
    if H & {"F", "FO"}: cred = "[F w]" if "F" in H else "[FO w]"
    aw = f"(\\ w ex [#equalsData (case [#unConstrData {cred}] (\\ kt [W [#equalsData [#constrData kt [#mkCons w [#mkCons {val} [#mkCons [#constrData kt ex] {T['low_1']}]]]]] {T['outs']}]))])"
    return c, f"(case [(case fs {aw} [#lessThanEqualsInteger [#unIData {T['start']}]]) (case [(case tag #tailList (\\ _ {T['dat_1']})) [#unMapData {S[1]}]] (\\ d _ [#unIData d]) {T['cre']})] unit)"
W = "(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
def opener(H):
    if {"U", "C"} <= H: return "(\\ k [U [C k]])"
    if "U" in H: return "(\\ k [U (\\ fs (case fs k))])"
    if {"Q", "C"} <= H: return "(\\ k [Q (\\ _ [C k])])"
    if "Q" in H: return "(\\ k [Q (\\ _ fs (case fs k))])"
    return OPEN
def program(body, H):
    order = [h for h in ("C", "U", "Q", "R", "RS", "N", "O", "Od", "Os", "F", "FO", "D", "T", "E", "M", "J", "G", "L", "OS") if h in H]
    DEFS = dict(globals()["DEFS"], O=opener(H))
    if "R" in H: DEFS["Od"] = "(\\ k x (case [R x] k))"
    if "RS" in H: DEFS["Os"] = "(\\ k x (case [RS x] k))"
    df = " ".join(f"{h} {DEFS[h] if h not in ('D','E','M','T','OS','FO') else DEFS[h].replace('O ', next(o for o in ('O','Od','Os') if o in H) + ' ')}" for h in order)
    return f"(let (W {W} {df}) {body})"
NEED = ("cre", "own", "ins", "outs", ("low", 1), ("dat", 1), "start")
import uplc
bits = lambda src: uplc.bits(uplc.parse(src))
def fixed(H):
    """bits of everything but the glue: found from one program whose glue is known (all values named by lambdas)"""
    H = frozenset(H); env = frozenset({"tag", "fs", "sig", ("txd", 8), ("txd", 9), *NEED}); c, body = final(env, H)
    names = [nm(n) for n in env]; return bits(program(f"(\\ {' '.join(names)} {body})", H)) - c - 4 * len(names)
def guess(env, st, H, memo={}):
    """a floor on what is still to pay: values not named yet cost at least a lambda and a variable, a record nobody opened yet an opening"""
    k = (env, st, H)
    A = access(env, H); Nb = A.N()[0]; t = 4 * len(st); on = set(st); shut = set(); lists = {x[0]: x[1] for x in st if not isinstance(x, str)}
    def reach(n):       # openings that must still happen before n is on the stack or named
        r = PAR[n][0] if isinstance(n, str) else n[0]; i = PAR[n][1] if isinstance(n, str) else n[1]
        while True:
            if any((r, j) in env or (r, j) in on for j in range(i + 1)): return
            if r in on or r in env: shut.add(r); return
            shut.add(r)
            if r not in PAR: return
            n = r; r, i = PAR[n]
    pay = 0; free = []
    for n in NEED:
        x = A.get(n)[0]; u = 2 if n == "cre" else 1
        if n == "start": x = min(x, 16 + Nb + 21 - 4 if "bnd" not in env else x)
        lo = 12 * u if n in on else 12 * u + 4
        if n == "d": lo = min(lo, 31 if ("dat", 1) in on else 35)
        if n == "outs": lo = min(lo, 18 + Nb if ("txd", 1) in on or ("txd", 1) in env else 22 + Nb)
        if x * u > lo:
            pay += lo
            if n not in on: free.append((n, x * u - lo))
        else: pay += x * u
    g = min(A.get(("txd", 8))[0] + 6, 18 if ("txd", 8) in on else 22); pay += g
    if "tag" not in env and "tag" not in on: pay += 29 + 12
    t += pay
    for n, over in free: 
        if over > 16 and n not in ("start", "outs", "ins"): reach(n)
    return t + 16 * len([r for r in shut if r not in ("ctx",)]) * (0 if H & {"D", "E", "T", "J", "L", "LL", "U"} else 1)
def search(H, slack, cap=4000, most=400000):
    """All programs within `slack` bits of the best order for this helper set; bits of the glue only."""
    H = frozenset(H); start = (frozenset(), ("ctx",)); dist = {start: 0}; q = [(0, 0, start)]; n = itertools.count(1); edges = {}; fin = {}
    t0 = time.time(); LIM = 1463 + slack - fixed(H); best = LIM; gs = {}
    while q:
        d, _, s = heapq.heappop(q)
        d = dist[s]
        if s in edges: continue
        if time.time() - t0 > 60: print("  time up", len(dist), "states"); break
        if len(dist) > most: print("  states cut off", len(dist)); break
        env, st = s
        if not st:
            f = final(env, H)
            if f:
                fin[s] = f
                if d + f[0] < best: best = d + f[0]
        es = []
        for c, t, e2, s2 in ops(env, st, H):
            if len(s2) > 7: continue
            z = (tidy(e2), s2); es.append((c, t, z))
            if z not in gs: gs[z] = guess(*z, H)
            if d + c < dist.get(z, 1e9) and d + c + gs[z] <= LIM: dist[z] = d + c; edges.pop(z, None); heapq.heappush(q, (d + c + gs[z], next(n), z))
        edges[s] = es
    back = {}; rq = [(f[0], next(n), s) for s, f in fin.items()]; heapq.heapify(rq); rev = {}
    for s, es in edges.items():
        for c, t, z in es: rev.setdefault(z, []).append((c, s))
    while rq:
        d, _, s = heapq.heappop(rq)
        if s in back: continue
        back[s] = d
        for c, p in rev.get(s, []):
            if p not in back: heapq.heappush(rq, (d + c, next(n), p))
    out = []; lim = LIM
    def walk(s, d, text):
        if len(out) >= cap: return
        if s in fin and d + fin[s][0] <= lim: out.append((d + fin[s][0], text.replace("%s", fin[s][1])))
        for c, t, z in edges.get(s, []):
            if z in back and d + c + back[z] <= lim: walk(z, d + c, text.replace("%s", t))
    walk(start, 0, "%s"); return best + fixed(H), out, len(dist)
CTX = P.scored("escrow")
def run(H, slack, **k):
    best, out, states = search(H, slack, **k); res = {}
    for g, body in out:
        src = program(body, H); r = P.price(src, CTX); res[src] = r
    ok = sorted((r[2], r[0], r[1], s) for s, r in res.items() if r)
    print(f"{'+'.join(sorted(H)):16} fixed {fixed(H)} least {best:5} states {states:7} orders {len(out):5} priced {len(ok):5}  " + ("  ".join(f"{p:.2f}/{b}/{u:.1f}" for p, b, u, _ in ok[:3])), "| fewest bits", min((b, round(u, 1)) for _, b, u, _ in ok) if ok else None, flush=True)
    return ok
if __name__ == "__main__":
    sl = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for h in ([["O"], ["O", "N"]] if len(sys.argv) < 3 else [x.split("+") for x in sys.argv[2:]]):
        ok = run(h, sl)
        if ok: Path("best-" + "+".join(h) + ".src").write_text(ok[0][3] + "\n")
