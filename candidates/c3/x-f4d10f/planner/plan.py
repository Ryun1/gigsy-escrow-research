#!/usr/bin/env python3
"""plan.py: the cheapest way to open a script context, exactly, over the moves below.
Values: ('D',path) a field as Data; ('P',path) its opened pair; ('L',path,i) its fields from i on; ('T',path) its tag; functions by name.
Moves:  [f x] and (case x (\\ _ f)) for f in headList tailList unConstrData [dropList n] and any helper; sndPair; (case pair #dropList);
        [dropList TAG list] with a tag already named; every value may be a variable.
Binders: (case pair (\\ tag fields ..)), (case list (\\ head tail ..)), (let v ..), [open (\\ a b ..) x], (case list [open (\\ a b tail ..)]).
Helpers: chains of U (unConstrData) R (all but the first) G (drop by the tag) H (head) 1-9 (drop n), and the waiting ones open/openG.
Everything is linear: a node costs 5.5 a bit + (times it runs) x (a step + the builtin's own run). Best-first search over sets of named values with an
admissible bound, so the answer is the least for the template and helper set given."""
import heapq, itertools, re, sys, time
from functools import lru_cache
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
MEM, CPU = .0577, .0000721
BIT = 5.5; STEP = 100 * MEM + 16000 * CPU
run = lambda cpu, mem: mem * MEM + cpu * CPU
RUN = dict(hd=run(83150, 32), tl=run(81663, 32), U=run(24588, 32), snd=run(141992, 32))
DROP = lambda n: run(116711 + 1957 * n, 4)
# (bits, steps, run) of a function written out
FN = dict(hd=(15, 2), tl=(15, 2), U=(11, 1), drop=(15, 2), snd=(19, 3))
TXT = dict(hd="#headList", tl="#tailList", U="#unConstrData", drop="#dropList", snd="#sndPair")

def b_once(bs, r): return sum(b[1] == r or b[1] == ('P', r[1]) and False for b in bs) == 1
def on(p, q):
    """is record p on the way to q (a loop's own element starts a way of its own)"""
    return q[:len(p)] == p and (p != () or not (q and isinstance(q[0], str)))

class Schema:
    """tag of each record on the way; guard: records whose fields may only be reached by dropping their tag"""
    def __init__(s, tags, guard=()): s.tags = tags; s.guard = set(guard)
    def tag(s, p):
        q = tuple(p)
        return s.tags.get(q, 0)

def op(sc, o, v):
    """what one letter of a chain does to a value, or None"""
    k = v[0]; g = k != 'T' and len(v) > 1 and v[1] in sc.guard
    if o == 'U': return ('P', v[1]) if k == 'D' else None
    if o == 'R':
        if k == 'P': return ('L', v[1], 0)
        if k == 'L': return None if g else ('L', v[1], v[2] + 1)
        return None
    if o == 'T': return ('L', v[1], v[2] + 1) if k == 'L' and not g else None
    if o == 'G': return ('L', v[1], sc.tag(v[1])) if k == 'P' else None
    if o == 'H': return ('D', v[1] + (v[2],)) if k == 'L' else None
    return ('L', v[1], v[2] + int(o)) if k == 'L' and not g else None
def chain(sc, ops, v):
    for o in ops:
        v = op(sc, o, v)
        if v is None: return None
    return v

def helper_body(ops, named):
    """cheapest way to write a chain on x: (bits, steps, run, text), given builtins that already have a name. By DP over the chain's prefixes."""
    def fn(o):
        n = {'U': 'U', 'H': 'hd', 'T': 'tl'}.get(o)
        if n:
            b, s = (12, 1) if n in named else FN[n]
            return b, s, RUN[n], (named[n] if n in named else TXT[n])
        if o.isdigit():
            b, s = (12, 1) if 'drop' in named else FN['drop']
            return b + 4 + 18, s + 2, DROP(int(o)), f"[{named.get('drop', '#dropList')} {o}]"
    best = {0: (12, 1, 0, "x")}; cost = lambda t: t[0] * BIT + t[1] * STEP + t[2]
    for j in range(1, len(ops) + 1):
        c = []; o = ops[j - 1]; b, s, r, t = best[j - 1]
        if fn(o): f = fn(o); c.append((b + f[0] + 4, s + f[1] + 1, r + f[2], f"[{f[3]} {t}]"))
        if o == 'G':
            f = (12, 1, named['drop']) if 'drop' in named else (*FN['drop'], '#dropList')
            c.append((b + 6 + f[0], s + 1 + f[1], r + DROP(1), f"(case {t} {f[2]})"))
        if o == 'R': c.append((b + 6 + 8 + 12, s + 4, r, f"(case {t} (\\ _ y y))"))
        if j > 1 and ops[j - 2] == 'R' and fn(o):
            b, s, r, t = best[j - 2]; f = fn(o)
            c.append((b + 6 + 4 + f[0], s + 2 + f[1], r + f[2], f"(case {t} (\\ _ {f[3]}))"))
        best[j] = min(c, key=cost)
    return best[len(ops)]

class Solver:
    def __init__(s, sc, seg, helpers=(), named=(), opens=(), roots=((),)):
        """helpers: chains; named: builtins given a name (hd tl U drop); opens: 'open' and/or 'openG'"""
        s.sc, s.seg = sc, seg; s.names = {}; nm = {}
        s.fun = {}                                 # function -> (bits, steps, run inside when called)
        s.pre = []; s.pre_bits = s.pre_steps = 0
        for n in named:
            nm2 = f"b{n}"; b, st = FN[n]; s.pre.append((nm2, TXT[n])); s.pre_bits += 8 + b; s.pre_steps += 2 + st; nm[n] = nm2
        s.nm = nm
        for f in FN: s.fun[f] = (12, 1, RUN.get(f, 0)) if f in nm else (*FN[f], RUN.get(f, 0))
        s.chains = {}
        for h in helpers:
            b, st, r, t = helper_body(h, nm); s.pre.append((f"h{h}", f"(\\ x {t})")); s.pre_bits += 8 + 4 + b; s.pre_steps += 3
            s.chains[h] = (12, 1, r + st * STEP); s.names[h] = f"h{h}"
        s.opens = {}
        for o in opens:
            U = nm.get('U', '#unConstrData'); ub, us = s.fun['U'][:2]; d = nm.get('drop', '#dropList'); db, ds = s.fun['drop'][:2]
            if o == 'open': t = f"(\\ k x (case [{U} x] (\\ _ y (case y k))))"; b, st, r = 8 + 6 + 4 + ub + 12 + 8 + 6 + 24, 1 + 1 + 1 + us + 1 + 2 + 1 + 2, RUN['U']
            else: t = f"(\\ k x (case (case [{U} x] {d}) k))"; b, st, r = 8 + 12 + 4 + ub + 12 + db + 12, 1 + 2 + 1 + us + 1 + ds + 1, RUN['U'] + DROP(1)
            s.pre.append((f"h{o}", t)); s.pre_bits += 8 + b; s.pre_steps += 3; s.opens[o] = r + st * STEP
        s.fun['open'] = (12, 1, s.opens[opens[0]]) if opens else (99999, 1, 0)
        s.universe(roots)
    # ---- the values worth having
    def universe(s, roots):
        sc = s.sc; goals = set(); s.count = {}; s.rel = {}
        def walk(g):
            mine = set(g['uses'])
            for u in g['uses']: goals.add(u); s.count[u] = s.count.get(u, 0) + 1
            for c in g['kids']: mine |= walk(c)
            s.rel[id(g)] = mine
            return mine
        walk(s.seg); vals = set()
        idx = {}
        for g in goals:
            if g[0] != 'D': continue
            root, p = g[1][:1] if g[1] and isinstance(g[1][0], str) else (), g[1]
            for n in range(len(root), len(p) + 1):
                vals.add(('D', p[:n]))
                if n < len(p): idx.setdefault(p[:n], set()).add(p[n])
        for g in goals:
            if g[0] in ('R', 'L'): idx.setdefault(g[1], set()).add(g[2]); [vals.add(('D', g[1][:n])) for n in range(len(g[1]) + 1)]; [idx.setdefault(g[1][:n], set()).add(g[1][n]) for n in range(len(g[1]))]
        for p, ii in idx.items():
            vals.add(('P', p)); vals.add(('T', p))
            for i in range(0, max(ii) + 1): vals.add(('L', p, i))
        kind = dict(D=0, P=1, T=1, L=2)
        s.vals = sorted(vals, key=lambda v: (len(v[1]), kind[v[0]], v[2] if v[0] == 'L' else 0)); s.id = {v: i for i, v in enumerate(s.vals)}
        s.idx = idx; fns = [(f, (f,)) for f in ('hd', 'tl', 'U')]
        # productions: target -> [(bits, steps, run, dep, form, int-needed)]
        s.prod = [[] for _ in s.vals]
        def add(t, b, st, r, dep, form, n=None, tagof=None):
            if t in s.id: s.prod[s.id[t]].append((b, st, r, s.id[dep], form, n, tagof))
        L = {'hd': 'H', 'tl': 'T', 'U': 'U'}
        for v in s.vals:
            if v[0] == 'T': continue
            rv = op(sc, 'R', v)
            cands = [(b, st, r, s.nm.get(f, TXT[f]), L[f], None) for f, (b, st, r) in s.fun.items() if f in L]
            cands += [(b, st, r, s.names[h], h, None) for h, (b, st, r) in s.chains.items()]
            db, ds, _ = s.fun['drop']
            cands += [(db + 4, ds + 1, DROP(n), s.nm.get('drop', '#dropList'), str(n), n) for n in range(1, 10)]
            for b, st, r, t, ops, n in cands:
                y = chain(sc, ops, v)
                if y: add(y, b + 4, st + 1, r, v, ('app', t), n)
                if rv:
                    y = chain(sc, ops, rv)
                    if y: add(y, b + 10, st + 2, r, v, ('rest', t), n)
            if v[0] == 'P':
                b, st, r = s.fun['snd']; add(('L', v[1], 0), b + 4, st + 1, r, v, ('app', '#sndPair')); add(('L', v[1], 0), 26, 4, 0, v, ('second',))
                add(('L', v[1], sc.tag(v[1])), 6 + db, 1 + ds, DROP(sc.tag(v[1])), v, ('app2', s.nm.get('drop', '#dropList')))
            if v[0] == 'L' and v[1] in sc.guard and v[2] == 0:      # the guard may also be met with the tag once it has a name
                add(('L', v[1], sc.tag(v[1])), db + 8, ds + 2, DROP(1), v, ('app', s.nm.get('drop', '#dropList')), sc.tag(v[1]), v[1])
        for k, mine in s.rel.items():                                 # the names a segment could want: whatever lies on the way to its fields
            m = 0
            for v, i in s.id.items():
                for g in mine:
                    if g[0] == 'L' and (v[0] == 'T' or on(v[1], g[1]) and (v[0] != 'L' or (g[1] == v[1] and v[2] <= g[2]) or (len(g[1]) > len(v[1]) and v[2] <= g[1][len(v[1])]))) or g[0] in ('D', 'R') and (v[0] == 'T' or on(v[1], g[1]) and (v[0] != 'L' or len(g[1]) > len(v[1]) and v[2] <= g[1][len(v[1])]) and (v[0] != 'D' or True)): m |= 1 << i; break
            s.rel[k] = m
        s.tags = [(s.id[v], sc.tag(v[1])) for v in s.vals if v[0] == 'T']; s.byw = {}
        for v in s.vals:                                              # lets of values, and what the openers give
            pass
    # ---- cheapest expression for every value, given the named ones
    def costs(s, G, w, back=False):
        key = (G, w)
        if not back and key in s.memo: return s.memo[key]
        if w not in s.byw: s.byw[w] = [[(b * BIT + w * (st * STEP + r), d, n, tg) for b, st, r, d, f, n, tg in ps] for ps in s.prod]
        var = 12 * BIT + w * STEP; lit = 18 * BIT + w * STEP; ints = {}
        for i, n in s.tags:
            if G >> i & 1: ints[n] = var
        c = []; ch = []
        for i, ps in enumerate(s.byw[w]):
            b = var if G >> i & 1 else 1e9; bi = -1
            for j, (k, d, n, tg) in enumerate(ps):
                x = k + c[d]
                if n is not None:
                    if tg is not None:
                        if not G >> s.id[('T', tg)] & 1: continue
                        x += var
                    else: x += ints.get(n, lit)
                if x < b: b = x; bi = j
            c.append(b); ch.append(bi)
        if back: return c, ch
        s.memo[key] = c
        return c
    # ---- binders
    def allbinders(s, seg):
        """[(value's index, its let only while unnamed, names it gives, cost, what)]"""
        out = []; w = seg['w']; rel = s.rel[id(seg)]
        def add(i, vs, bits, steps, r, *what):
            m = sum({s.bit(v) for v in vs if v}) & rel
            if m and rel >> i & 1: out.append((i, m, bits * BIT + w * (steps * STEP + r), what))
        for i, v in enumerate(s.vals):
            k, p = v[0], v[1]
            if k == 'P' and p in s.idx: x = (('T', p), ('L', p, 0)); add(i, x, 14, 3, 0, 'case', v, x)
            elif k == 'L':
                g = p in s.sc.guard and v[2] == 0 and s.sc.tag(p) != 0; q = p + (v[2],)
                x = (('D', q), None if g else ('L', p, v[2] + 1))
                if x[0] in s.id:
                    add(i, x, 14, 3, 0, 'case', v, x)
                    if q in s.idx:
                        for o, r in s.opens.items():
                            a = s.opened(o, q)
                            if a: add(i, (*a, x[1]), 34, 6, r, 'copen', v, (*a, x[1]), o)
                            for o2, r2 in s.opens.items():
                                if a and a[0] in s.id and a[0][1] in s.idx:
                                    a2 = s.opened(o2, a[0][1])
                                    if a2: add(i, (*a2, a[1], x[1]), 34 + 16 + 4, 6 + 3, r + r2, 'copen2', v, (*a2, a[1], x[1]), o, o2)
                if len([j for j in s.idx[p] if j >= v[2]]) > 1 and (v[2] == 0 or v[2] in s.idx[p] or v[2] == s.sc.tag(p)): add(i, (v,), 8, 2, 0, 'let', v, (v,))
            elif k == 'D' and s.count.get(v, 0) > (0 if seg['kids'] else 1): add(i, (v,), 8, 2, 0, 'let', v, (v,))
            if k == 'D' and p in s.idx:
                for o, r in s.opens.items():
                    a = s.opened(o, p)
                    if a:
                        add(i, a, 28, 5, r, 'open', v, a, o)
                        for o2, r2 in s.opens.items():
                            if a[0] in s.id and a[0][1] in s.idx:
                                a2 = s.opened(o2, a[0][1])
                                if a2: add(i, (*a2, a[1]), 28 + 16 + 4, 5 + 3, r + r2, 'open2', v, (*a2, a[1]), o, o2)
        return out
    def binders(s, G, c, seg):
        k = id(seg)
        if k not in s.bind: s.bind[k] = s.allbinders(seg)
        return [(x + c[i], G | m, what) for i, m, x, what in s.bind[k] if m & ~G and c[i] < 1e8]
    def opened(s, o, p):
        if p in s.sc.guard and o == 'open' and s.sc.tag(p): return None
        i = 0 if o == 'open' else s.sc.tag(p)
        if i > max(s.idx[p]): return None
        return (('D', p + (i,)), ('L', p, i + 1))
    def bit(s, v): return 1 << s.id[v] if v in s.id else 0
    # ---- lower bound: every record still closed has to be opened, by itself, once
    def low(s, seg, G):
        if id(seg) not in s.lowt:
            base = 0; ch = {}
            def go(g, new):
                nonlocal base
                for v in g['new'] if new else (): new = new | {v}
                for u in g['uses']:
                    if u[0] in 'DN' and u[0] != 'drop': base += 12 * BIT + g['w'] * STEP
                    else: base += min(12, FN[u[0]][0]) * BIT + g['w'] * STEP
                    if u[0] != 'D' or u in g['new']: continue
                    p = u[1]; l = []; q = p[:-1]; d = p
                    while True:
                        n = d[len(q)]; near = 0
                        if q in s.idx:
                            before = [j for j in s.idx[q] if j < n]; near = n - (max(before) + 1 if before else 0) if n != s.sc.tag(q) and s.gap else 0
                            l.append((d, q, sum({s.bit(x) for x in [('P', q)] + [('L', q, j) for j in range(n + 1)]}), sum({s.bit(('L', q, j)) for j in range(max(0, n - 2), n + 1)}) if near > 2 else None))
                        if not q or isinstance(q[-1], str): break
                        l.append((None, s.bit(('D', q)), 0, 0)); d = q; q = q[:-1]
                    k = (s.bit(u), tuple(l)); ch[k] = min(ch.get(k, 1e9), g['w'])
                for c in g['kids']: go(c, new)
            go(seg, frozenset()); s.lowt[id(seg)] = (base, sorted(ch.items(), key=lambda x: x[1]))
        base, ch = s.lowt[id(seg)]; ow = {}; dw = {}; gw = {}
        for (ub, l), w in ch:                                         # lightest first, so the first to need something pays the least
            if ub & G: continue
            for d, q, m, near in l:
                if d is None:
                    if q & G: break
                    continue
                if d not in dw:
                    dw[d] = w
                    if near is not None and not near & G: gw[d] = w
                if not m & G and q not in ow: ow[q] = w
        L = s.lam * BIT
        return base + (21 * len(ow) + 19 * len(dw) + 30 * len(gw)) * L + 3 * STEP * (sum(ow.values()) + sum(dw.values()) + sum(gw.values()))
    # ---- best first
    def solve(s, seg, G, keep=1, slack=0, bound=1e9):
        """[(cost, binders, kids' plans)] cheapest first"""
        for v in seg['new']: G |= s.bit(v)
        G &= s.rel[id(seg)]
        key = (id(seg), G)
        if keep == 1 and key in s.done: return s.done[key]
        w = seg['w']; heap = [(s.low(seg, G), 0, 0, G, ())]; best = {G: 0}; fin = []; n = 0; top = bound; tie = itertools.count(1)
        while heap:
            f, _, g, G, bs = heapq.heappop(heap)
            if f > top + slack + 1e-6: break
            if best.get(G, 1e9) < g - 1e-6: continue
            s.nodes += 1; c = s.costs(G, w); t = g
            for u in seg['uses']: t += c[s.id[u]] if u[0] == 'D' else (12 if any(G >> i & 1 and n == u[1] for i, n in s.tags) else 18) * BIT + w * STEP if u[0] == 'N' else s.fun[u[0]][0] * BIT + w * s.fun[u[0]][1] * STEP
            kids = []
            for k in seg['kids']:
                if t > top + slack: break
                r = s.solve(k, G)[0]; t += r[0]; kids.append(r)
            else:
                if t <= top + slack + 1e-6: fin.append((t, next(tie), bs, kids, G)); top = min(top, t) 
            for bc, H, what in s.binders(G, c, seg):
                h = g + bc
                if h >= best.get(H, 1e9) - 1e-9: continue
                lo = h + s.low(seg, H)
                if lo > top + slack + 1e-6: continue
                best[H] = h; heapq.heappush(heap, (lo, next(tie), h, H, bs + (what,)))
        fin.sort(); fin = [(t, bs, kids, G) for t, _, bs, kids, G in fin if t <= top + slack + 1e-6][:max(keep, 1)] or [(1e9, (), [], 0)]
        if keep == 1: s.done[key] = fin
        return fin
    def best(s, keep=1, slack=0, bound=1e9):
        s.memo = {}; s.done = {}; s.lowt = {}; s.bind = {}; s.nodes = 0
        # what a call covers, against the price of a call: scales the bits in the bound, so that it stays below the truth
        s.gap = not any(c.isdigit() for h in s.chains for c in h); cover = lambda h: 21 * h.count('U') + 19 * h.count('H')
        s.lam = min([1] + [16 / 19] * ('hd' in s.nm) + [16 / max(16, cover(h)) for h in s.chains] + [46 / 59, 66 / 99] * bool(s.opens))
        pre = s.pre_bits * BIT + s.pre_steps * STEP; f = s.solve(s.seg, 0, keep, slack, bound - pre)
        return [(t + pre, b, k, G) for t, b, k, G in f]
    # ---- text
    def expr(s, v, env, G, w):
        c, ch = s.costs(G, w, True)
        def go(i):
            if G >> i & 1 and ch[i] == -1: return env[s.vals[i]]
            b, st, r, d, form, n, tg = s.prod[i][ch[i]]; x = go(d)
            if n is not None:
                k = [env[('T', tg)]] if tg is not None else [env[s.vals[j]] for j, m in s.tags if G >> j & 1 and m == n]
                f = form[1]; f = f"{f} {k[0] if k else n}"
                return f"[{f} {x}]" if form[0] == 'app' else f"(case {x} (\\ _ [{f}]))"
            return {'app': lambda: f"[{form[1]} {x}]", 'rest': lambda: f"(case {x} (\\ _ {form[1]}))", 'second': lambda: f"(case {x} (\\ _ y y))", 'app2': lambda: f"(case {x} {form[1]})"}[form[0]]()
        return go(s.id[v])
    mark = None; resid = '#headList'
    def write(s, plan, tree):
        cnt = itertools.count()
        def go(seg, plan, env, G):
            _, bs, kids, _ = plan; env = dict(env); w = seg['w']
            for v in seg['new']: env[v] = seg['new'][v]; G |= s.bit(v)
            opening = []; res = None; head = ""; bs = list(bs)
            if seg['lams'] is not None:
                r = next(iter(seg['new'])); k = next((j for j, b in enumerate(bs) if b[0] == 'chain' and b[1] == r), None)
                if k is not None and b_once(bs, r): bs.insert(0, bs.pop(k)); head = "eta"
            for b in bs:
                x = None if head == "eta" else s.expr(b[1], env, G, w); ns = []; keep = b[2]
                for v in keep:
                    if v is None or v not in s.id: ns.append("_")
                    else: ns.append(f"n{next(cnt)}")
                for v, n in zip(keep, ns):
                    if n != "_": env[v] = n; G |= s.bit(v)
                if b[-1] == 'RES': s.resid = b[-2]
                if head == "eta":
                    ns += seg['lams']; head = "done"; opening.append(("[h" + " [h".join(b[3]) + f" (\\ {' '.join(ns)} ", ")" + "]" * len(b[3]))); continue
                ch = b[3] if b[0] in ('chain', 'cchain') else ()
                opening.append({'case': lambda: (f"(case {x} (\\ {' '.join(ns)} ", "))"), 'let': lambda: (f"[(\\ {ns[0]} ", f") {x}]"),
                                'chain': lambda: ("[h" + " [h".join(ch) + f" (\\ {' '.join(ns)} ", ")" + "]" * (len(ch) - 1) + f" {x}]"),
                                'cchain': lambda: (f"(case {x} " + "[h" + " [h".join(ch) + f" (\\ {' '.join(ns)} ", ")" + "]" * len(ch) + ")")}[b[0]]())
            if seg['lams'] is not None and head != "done": opening.insert(0, (f"(\\ {' '.join([next(iter(seg['new'].values()))] + seg['lams'])} ", ")"))
            it = iter(kids)
            def text(t):
                if isinstance(t, dict): return go(t, next(it), env, G)
                if isinstance(t, tuple) and t[0] == 'R': return s.resid
                if isinstance(t, tuple) and t[0] == 'N': return next((env[s.vals[j]] for j, m in s.tags if G >> j & 1 and m == t[1]), str(t[1]))
                if t == ('open',): return 'h' + next(iter(s.opens))
                if isinstance(t, tuple): return s.expr(t, env, G, w) if t[0] in ('D', 'L') else s.nm.get(t[0], TXT[t[0]])
                if isinstance(t, str): return t
                return t[0] + " ".join(map(text, t[1:])) + (")" if t[0] == "(" else "]")
            body = text(seg['body'])
            for a, z in reversed(opening): body = a + body + z
            if s.mark == seg['wn']: body = f"(! (~ {body}))"
            return body
        def outer(t): return go(t, plan, {}, 0) if isinstance(t, dict) else t if isinstance(t, str) else 'h' + next(iter(s.opens), '?') if t == ('open',) else t[0] + " ".join(map(outer, t[1:])) + (")" if t[0] == "(" else "]")
        t = outer(tree)
        for n, x in reversed(s.pre): t = f"[(\\ {n} {t}) {x}]"
        return re.sub(r"\s+", " ", t)

# ---------- templates ----------
def path(t):
    r = t[1:].split("."); return tuple(int(x) if x.isdigit() else x for x in r if x != "")
def template(src, weights):
    """@0.8 a field of the context, @x.1 a field of a loop's own x, @hd @tl @U builtins that may be shared; (SEG w (path name ..) body) runs weights[w] times"""
    ts = re.findall(r"[()\[\]]|[^\s()\[\]]+", re.sub(r";[^\n]*", "", src))
    def rd():
        t = ts.pop(0)
        if t in "([":
            l = [t]
            while ts[0] not in ")]": l.append(rd())
            ts.pop(0); return l
        return t
    def conv(t, seg):
        if isinstance(t, str):
            if t[0] == "@":
                if t[1] == "/": v = ('L', path('@' + t[2:].split(':')[0]), int(t.split(':')[1])); seg['uses'].append(v); return v
                if t == "@open" and not seg: return ('open',)
                if t == "@open": seg['uses'].append(('open',)); return ('open',)
                v = ('R', path('@' + t[2:].strip('D').split(':')[0]), int(t.split(':')[1]), 'D' if t[2] == 'D' else 'L') if t[1] == ">" else ('N', int(t[2:])) if t[1] == "=" else (t[1:],) if t[1:] in FN else ('D', path(t))
                seg['uses'].append(v); return v
            return t
        if t[1:2] == ["SEGL"]:
            k = conv([t[0], "SEG", t[2], t[3], t[5]], seg); k['lams'] = t[4][2:]; return k
        if t[1:2] == ["SEG"]:
            new = {('D', path("@" + a) if a != "ctx" else ()): b for a, b in zip(t[3][1::2], t[3][2::2])}
            k = dict(lams=None, w=weights[t[2]], wn=t[2], new=new, uses=[], kids=[]); k['body'] = conv(t[4], k)
            if seg: seg['kids'].append(k)
            return k
        return [t[0]] + [conv(x, seg) for x in t[1:]]
    return conv(rd(), None)
