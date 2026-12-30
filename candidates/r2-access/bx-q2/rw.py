from core import *
import itertools
_n = [0]
def fresh(p="v"): _n[0] += 1; return f"{p.rstrip('0123456789_') or 'v'}{_n[0]}"
def kids(t):
    k = t[0]
    if k == "l": return (t[2],)
    if k == "a": return (t[1], t[2])
    if k == "c": return (t[1], *t[2])
    if k == "s": return t[2]
    return ()
def withkids(t, ks):
    k = t[0]
    if k == "l": return ("l", t[1], ks[0])
    if k == "a": return ("a", *ks)
    if k == "c": return ("c", ks[0], tuple(ks[1:]))
    if k == "s": return ("s", t[1], tuple(ks))
    return t
def size(t): return 1 + sum(map(size, kids(t)))
def fv(t):
    if t[0] == "v": return {t[1]}
    s = set()
    for x in kids(t): s |= fv(x)
    if t[0] == "l": s.discard(t[1])
    return s
def count(x, t): return (t[1] == x) if t[0] == "v" else sum(count(x, y) for y in kids(t))
def uniq(t, m={}):
    if t[0] == "v": return ("v", m.get(t[1], t[1]))
    if t[0] == "l": n = fresh(t[1]); return ("l", n, uniq(t[2], {**m, t[1]: n}))
    return withkids(t, [uniq(x, m) for x in kids(t)]) if kids(t) else t
def sub(t, x, e):
    if t[0] == "v": return e if t[1] == x else t
    ks = kids(t); return withkids(t, [sub(k, x, e) for k in ks]) if ks else t
def walk(t, path=(), scope=()):
    yield path, t, scope
    sc = (*scope, t[1]) if t[0] == "l" else scope
    for i, k in enumerate(kids(t)): yield from walk(k, (*path, i), sc)
def get(t, p):
    for i in p: t = kids(t)[i]
    return t
def put(t, p, e):
    if not p: return e
    ks = list(kids(t)); ks[p[0]] = put(ks[p[0]], p[1:], e); return withkids(t, ks)
A = lambda f, *xs: A(("a", f, xs[0]), *xs[1:]) if xs else f
def Lm(ns, b):
    for n in reversed(ns): b = ("l", n, b)
    return b
def strip(t, n):
    ns = []
    while len(ns) < n:
        if t[0] != "l": return None, t
        ns.append(t[1]); t = t[2]
    return ns, t
def let(x, e, b): return ("a", ("l", x, b), e)
islet = lambda t: t[0] == "a" and t[1][0] == "l"
CTR = lambda t: t[0] == "c" and t[1][0] == "s" and len(t[2]) == 1 and t[1][1] == 0
def local(t):
    k = t[0]
    if islet(t):
        x, B, e = t[1][1], t[1][2], t[2]; n = count(x, B)
        if n <= 1 or size(e) <= 3 or n <= 2: yield sub(B, x, e)
        if n >= 2:
            for p, u, _ in walk(B):
                if u == ("v", x): yield let(x, e, put(B, p, e))
        if islet(B) and x not in fv(B[2]): yield let(B[1][1], B[2], let(x, e, B[1][2]))
        if islet(B) and x not in fv(B[2]): yield ("c", ("s", 0, (e, B[2])), (Lm([x, B[1][1]], B[1][2]),)); yield A(Lm([x, B[1][1]], B[1][2]), e, B[2])
        if CTR(B) and not any(x in fv(y) for y in B[1][2]): yield ("c", ("s", 0, (e, *B[1][2])), (("l", x, B[2][0]),))
        # let inwards
        if B[0] == "l": yield ("l", B[1], let(x, e, B[2]))
        if B[0] == "a":
            if x not in fv(B[1]): yield ("a", B[1], let(x, e, B[2]))
            if x not in fv(B[2]): yield ("a", let(x, e, B[1]), B[2])
        if B[0] == "c":
            if not any(x in fv(b) for b in B[2]): yield ("c", let(x, e, B[1]), B[2])
            if x not in fv(B[1]) and len(B[2]) == 1:
                yield ("c", B[1], (let(x, e, B[2][0]),))
                ns, b = strip(B[2][0], 2)
                if ns: yield ("c", B[1], (Lm(ns, let(x, e, b)),))
        if islet(e): yield let(e[1][1], e[2], let(x, e[1][2], B))
        if e[0] == "c" and len(e[2]) == 1:
            ns, b = strip(e[2][0], 2)
            if ns: yield ("c", e[1], (Lm(ns, let(x, b, B)),))
    if CTR(t):
        es = t[1][2]; ns, b = strip(t[2][0], len(es))
        if ns:
            for i in range(len(es)):
                r = [*es[:i], *es[i + 1:]]; m = [*ns[:i], *ns[i + 1:]]
                yield let(ns[i], es[i], ("c", ("s", 0, tuple(r)), (Lm(m, b),)))
                if es[i][0] != "l" or True:
                    if len(r): yield ("c", ("s", 0, tuple(r)), (Lm(m, let(ns[i], es[i], b)),))
                if i: q = [es[i], *r]; yield ("c", ("s", 0, tuple(q)), (Lm([ns[i], *m], b),))
            u = b
            for n, e in reversed(list(zip(ns, es))): u = let(n, e, u)
            yield u
            if islet(b) and not (set(ns) & fv(b[2])): yield ("c", ("s", 0, (*es, b[2])), (Lm([*ns, b[1][1]], b[1][2]),))
    if k == "a":
        f, e = t[1], t[2]
        if islet(f): yield let(f[1][1], f[2], ("a", f[1][2], e))
        if islet(e): yield let(e[1][1], e[2], ("a", f, e[1][2]))
        if f[0] == "a" and f[1][0] == "l" and f[1][2][0] == "l": yield let(f[1][1], f[2], let(f[1][2][1], e, f[1][2][2]))
        if f[0] == "a" and f[1] == ("b", "equalsData"): yield A(f[1], e, f[2])
        if f[0] == "c":
            if len(f[2]) == 1:
                ns, b = strip(f[2][0], 2)
                if ns: yield ("c", f[1], (Lm(ns, ("a", b, e)),))
            yield ("c", f[1], tuple(("e",) if b == ("e",) else ("a", b, e) for b in f[2]))
        if e[0] == "c":
            if len(e[2]) == 1:
                ns, b = strip(e[2][0], 2)
                if ns: yield ("c", e[1], (Lm(ns, ("a", f, b)),))
            elif size(f) <= 6: yield ("c", e[1], tuple(("e",) if b == ("e",) else ("a", f, b) for b in e[2]))
        if f == ("b", "headList"):
            a, b = fresh("h"), fresh("t"); yield ("c", e, (Lm([a, b], ("v", a)),))
            yield ("c", e, (("l", a, ("v", b)),)) if False else ("c", e, (Lm([a, b], ("v", a)),))
        if f == ("b", "tailList"): a, b = fresh("h"), fresh("t"); yield ("c", e, (Lm([a, b], ("v", b)),))
        if f == ("b", "tailList") and e[0] == "a" and e[1] == ("b", "tailList"): yield ("c", e[2], (("l", fresh("h"), ("b", "tailList")),)); yield A(("b", "dropList"), ("k", "int", 2), e[2])
    if k == "l" and t[2][0] == "a" and t[2][2] == ("v", t[1]) and t[1] not in fv(t[2][1]): yield t[2][1]
    if k == "l" and islet(t[2]) and t[1] not in fv(t[2][2]): yield let(t[2][1][1], t[2][2], ("l", t[1], t[2][1][2]))
    if k == "c":
        s, bs = t[1], t[2]
        if islet(s): yield let(s[1][1], s[2], ("c", s[1][2], bs))
        if s[0] == "c" and len(s[2]) == 1:
            ns, b = strip(s[2][0], 2)
            if ns: yield ("c", s[1], (Lm(ns, ("c", b, bs)),))
        if s[0] == "c" and len(s[2]) == 2: yield ("c", s[1], tuple(("e",) if b == ("e",) else ("c", b, bs) for b in s[2]))
        if len(bs) == 1:
            ns, b = strip(bs[0], 2)
            if ns:
                x, y = ns
                if b[0] == "a" and not {x, y} & fv(b[2]): yield ("a", ("c", s, (Lm(ns, b[1]),)), b[2])
                if b[0] == "a" and not {x, y} & fv(b[1]): yield ("a", b[1], ("c", s, (Lm(ns, b[2]),)))
                if b[0] == "a" and b[2] == ("v", y) and y not in fv(b[1]): yield ("c", s, (("l", x, b[1]),))
                if b[0] == "c" and b[1] == ("v", y) and not {x, y} & set().union(*map(fv, b[2])): yield ("c", ("a", ("b", "tailList"), s), b[2]); yield ("c", ("c", s, (Lm([x, y], ("v", y)),)), b[2])
                if islet(b) and not {x, y} & fv(b[2]): yield let(b[1][1], b[2], ("c", s, (Lm(ns, b[1][2]),)))
                if b[0] == "c" and not {x, y} & set().union(*map(fv, b[2])): yield ("c", ("c", s, (Lm(ns, b[1]),)), b[2])
                if b[0] == "c" and not {x, y} & fv(b[1]) and len(b[2]) == 1: 
                    ms, bb = strip(b[2][0], 2)
                    if ms: yield ("c", b[1], (Lm(ms, ("c", s, (Lm(ns, bb),))),))
            if bs[0][0] == "l" and bs[0][1] not in fv(bs[0][2]) and bs[0][2] == ("b", "tailList"): yield A(("b", "tailList"), A(("b", "tailList"), s))
def lca(ps):
    n = 0
    while all(len(p) > n for p in ps) and len({p[n] for p in ps}) == 1: n += 1
    return ps[0][:n]
def replace_all(t, ps, e):
    for p in ps: t = put(t, p, e)
    return t
def binders(root, L, need_):
    """places at or above L where all of need_ is in scope"""
    r = []
    for n in range(len(L), -1, -1):
        p = L[:n]; sc = set(); u = root
        for i in p:
            if u[0] == "l": sc.add(u[1])
            u = kids(u)[i]
        if not need_ <= sc: break
        r.append(p)
    if len(r) > 5: r = r[:3] + r[-2:]
    return r
def cse(root, W):
    g = {}
    for p, t, sc in W:
        if t[0] in "vke" or (t[0] == "b" and FORCEFREE(t)): continue
        g.setdefault(key(t), []).append((p, t))
    for occ in g.values():
        if len(occ) < 2: continue
        ps = [p for p, _ in occ]; t = occ[0][1]
        sets = [ps] if len(ps) <= 2 else [ps, *[[q for q in ps if q != p] for p in ps]] if len(ps) <= 5 else [ps]
        for qs in sets:
            for at in binders(root, lca(qs), fv(t)):
                x = fresh("c"); r = replace_all(root, qs, ("v", x)); yield put(r, at, let(x, t, get(r, at)))
def FORCEFREE(t): return not uplc.FORCES.get(t[1])
def anti(a, b, ea, eb, holes):
    """template of a and b with holes; ea/eb bound names maps"""
    if a[0] == b[0]:
        if a[0] == "v":
            if ea.get(a[1], a[1]) == eb.get(b[1], b[1]): return a
        elif a[0] == "l":
            m = object(); return (lambda r: r and ("l", a[1], r))(anti(a[2], b[2], {**ea, a[1]: m}, {**eb, b[1]: m}, holes))
        elif len(kids(a)) == len(kids(b)) and kids(a) and (a[0] != "s" or a[1] == b[1]):
            r = [anti(x, y, ea, eb, holes) for x, y in zip(kids(a), kids(b))]
            return None if any(x is None for x in r) else withkids(a, r)
        elif not kids(a) and a == b: return a
    if fv(a) & set(ea) or fv(b) & set(eb): return None
    ka, kb = key(a), key(b)
    for n, x, y in holes:
        if key(x) == ka and key(y) == kb: return ("v", n)
    if len(holes) == 1: return None
    n = fresh("p"); holes.append((n, a, b)); return ("v", n)
def antiunify(root, W):
    c = [(p, t) for p, t, _ in W if t[0] in "alc" and 5 <= size(t) <= 40]
    for (p, a), (q, b) in itertools.combinations(c, 2):
        if a[0] != b[0] or p == q[:len(p)] or q == p[:len(q)]: continue
        hs = []; r = anti(a, b, {}, {}, hs)
        if r is None or r[0] == "v" or len(hs) != 1: continue
        n, x, y = hs[0]
        if size(r) - count(n, r) < 4: continue
        for at in binders(root, lca([p, q]), fv(r) - {n}):
            f = fresh("g"); z = put(put(root, p, A(("v", f), x)), q, A(("v", f), y))
            yield put(z, at, let(f, ("l", n, r), get(z, at)))
def uses(root, x):
    """maximal application spines headed by x: (path, args)"""
    def go(t, p):
        if t[0] == "a":
            args = []; f = t; q = p; sp = []
            while f[0] == "a": args.append((f[2], (*q, 1))); f = f[1]; q = (*q, 0)
            if f == ("v", x): yield p, [a for a, _ in reversed(args)]
            elif f[0] != "v" or True: yield from go(f, q) if f[0] != "v" else ()
            for a, r in args: yield from go(a, r)
        elif t == ("v", x): yield p, []
        else:
            for i, k in enumerate(kids(t)): yield from go(k, (*p, i))
    return list(go(root, ()))
def params(root, W):
    for p, t, sc in W:
        fs = []
        if islet(t) and t[2][0] == "l": fs.append((t[1][1], t[2], (*p, 1), (*p, 0, 0)))
        if CTR(t):
            ns, b = strip(t[2][0], len(t[1][2]))
            if ns: fs += [(n, e, (*p, 0, i), (*p, 1, *([0] * len(ns)))) for i, (n, e) in enumerate(zip(ns, t[1][2])) if e[0] == "l"]
        for x, f, pf, pb in fs:
            body = get(root, pb); us = uses(body, x)
            if not us: continue
            m = min(len(a) for _, a in us); ns = []; B = f
            while B[0] == "l" and len(ns) < m: ns.append(B[1]); B = B[2]
            m = len(ns)
            if not m: continue
            nested = any(count(x, a) for _, as_ in us for a in as_)
            def rebuild(nf, ch):
                b = body
                for q, as_ in sorted(us, key=lambda u: -len(u[0])):
                    # innermost first, reading the current args so nested uses survive
                    cur = get(b, q); xs = []
                    while cur != ("v", x): xs.append(cur[2]); cur = cur[1]
                    b = put(b, q, ch(xs[::-1]))
                return put(put(root, pb, b), pf, nf)
            V_ = ("v", x)
            for i in range(m):
                for j in range(i + 1, m):
                    o = list(range(m)); o[i], o[j] = o[j], o[i]
                    yield rebuild(Lm([ns[k] for k in o], B), lambda xs: A(V_, *[xs[k] for k in o], *xs[m:]))
            for i in range(m):
                as_ = [a[i] for _, a in us]; r = [*range(i), *range(i + 1, m)]; ks = {key(a) for a in as_}
                if count(ns[i], B) == 0 and (r or len(us[0][1]) > 1): yield rebuild(Lm([ns[k] for k in r], B), lambda xs: A(V_, *[xs[k] for k in r], *xs[m:]))
                if len(ks) == 1 and (r or len(us[0][1]) > 1): yield rebuild(Lm([ns[k] for k in r], sub(B, ns[i], as_[0])), lambda xs: A(V_, *[xs[k] for k in r], *xs[m:]))
                # wrapper common to every argument goes inside
                if all(a[0] == "a" for a in as_) and len({key(a[1]) for a in as_}) == 1:
                    yield rebuild(Lm(ns, sub(B, ns[i], ("a", as_[0][1], ("v", ns[i])))), lambda xs: A(V_, *xs[:i], xs[i][2], *xs[i + 1:]))
                # wrapper common to every use of the parameter goes outside
                ctxs = {key(u[1]) if u[0] == "a" and u[2] == ("v", ns[i]) else None for u in [get(B, q[:-1]) if q else B for q, u, _ in walk(B) if u == ("v", ns[i])]}
                if len(ctxs) == 1 and None not in ctxs:
                    w = next(get(B, q[:-1])[1] for q, u, _ in walk(B) if u == ("v", ns[i]))
                    if not fv(w) & set(ns): yield rebuild(Lm(ns, unwrap(B, w, ns[i])), lambda xs: A(V_, *xs[:i], ("a", w, xs[i]), *xs[i + 1:]))
                for j in range(m):
                    if j != i and all(key(a[i]) == key(a[j]) for _, a in us): yield rebuild(Lm([ns[k] for k in r], sub(B, ns[i], ("v", ns[j]))), lambda xs: A(V_, *[xs[k] for k in r], *xs[m:]))
            # result wrapper in or out
            par = [get(body, q[:-1]) if q else None for q, _ in us]
            if all(u is not None and u[0] == "a" and u[2] == get(body, q) and q[-1] == 1 for u, (q, _) in zip(par, us)) and len({key(u[1]) for u in par}) == 1 and not nested and all(len(a) == m for _, a in us):
                w = par[0][1]; b = body
                for q, _ in sorted(us, key=lambda u: -len(u[0])): b = put(b, q[:-1], get(b, q))
                yield put(put(root, pb, b), pf, Lm(ns, ("a", w, B)))
            if B[0] == "a" and not fv(B[1]) & set(ns) and size(B[1]) <= 4 and all(len(a) == m for _, a in us):
                yield rebuild(Lm(ns, B[2]), lambda xs: ("a", B[1], A(V_, *xs)))
def unwrap(t, w, x):
    if t[0] == "a" and t[2] == ("v", x) and t[1] == w: return t[2]
    ks = kids(t); return withkids(t, [unwrap(k, w, x) for k in ks]) if ks else t
ATOMS = [("e",), ("k", "unit", ()), ("k", "bool", False), ("k", "bool", True), ("k", "int", 0), ("b", "listData"), ("b", "equalsData"), ("b", "unConstrData"), ("b", "headList"), ("b", "tailList"), ("b", "dropList")]
def mutate(root, W):
    """unproved replacements: only the tests keep these honest"""
    for p, t, sc in W:
        if not p: continue
        for x in dict.fromkeys(sc):
            if t != ("v", x): yield put(root, p, ("v", x))
        for a in ATOMS:
            if a != t: yield put(root, p, a)
        if kids(t):
            for q, u, _ in walk(t):
                if q and len(q) <= 6 and fv(u) <= set(sc) : yield put(root, p, u)
        if t[0] == "l": yield put(root, p, ("l", t[1], ("l", fresh("u"), t[2])))
def neighbours(root, wild=1.0):
    W = list(walk(root))
    for p, t, _ in W:
        for u in local(t): yield "local", put(root, p, u)
    for u in cse(root, W): yield "cse", u
    for u in antiunify(root, W): yield "anti", u
    for u in params(root, W): yield "param", u
    if wild:
        for u in mutate(root, W):
            if wild >= 1 or random.random() < wild: yield "mut", u
