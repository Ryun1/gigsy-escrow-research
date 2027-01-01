"""fast.py NAME.. [-b BITPRICE]: the same optimisation as plan.py, record by record. Names in one record touch another only through what the parent offers
(the cost of each value below it), so the least plan is a small search inside each record and a sum over the records under it. All helper sets in seconds.
Each binder goes in the scope, of those that hold all its uses, that runs least often. Checked against plan.py's search over the whole set of names."""
import sys; from go1 import *; import plan as PL
class Fast(Solver):
    def setup(s):
        # where every use runs, and the scopes that hold all the uses under a value
        s.under = {}; s.segs = []; bw = {}
        def walk(g, up):
            up = up + [g]; s.segs.append(g)
            for u in g['uses']:
                if u[0] == 'D':
                    for v in s.vals:
                        if on(v[1], u[1]) and (v[0] != 'L' or len(u[1]) > len(v[1]) and u[1][len(v[1])] >= v[2]) or v == u: s.under.setdefault(v, []).append(up)
                if u[0] == 'L':
                    for v in s.vals:
                        if on(v[1], u[1]) and (v[1] != u[1] or v[0] != 'L' or v[2] <= u[2]) and (v[0] != 'L' or v[1] == u[1] or u[1][len(v[1])] >= v[2]): s.under.setdefault(v, []).append(up)
                if u[0] == 'N':
                    for v in s.vals:
                        if v[0] == 'T' and s.sc.tag(v[1]) == u[1]: s.under.setdefault(v, []).append(up)
            for k in g['kids']: walk(k, up)
        walk(s.seg, []); s.place = {}
        roots = {v: g for g in s.segs for v in g['new']}
        for v in s.vals:
            ups = s.under.get(v)
            if not ups: continue
            com = [g for g in ups[0] if all(any(g is h for h in u) for u in ups)]
            r = ('D', v[1][:1] if v[1] and isinstance(v[1][0], str) else ())
            if r in roots: com = com[[g is roots[r] for g in com].index(True):] if any(g is roots[r] for g in com) else com
            s.place[v] = min(com, key=lambda g: g['w'])
        s.res = [u for g in s.segs for u in g['uses'] if u[0] == 'R']; s.resw = max([g['w'] for g in s.segs if s.resseg(g)], default=0)
        s.W = sorted({g['w'] for g in s.segs}); s.uses = {}; s.fixedcost = 0; s.ints = []
        for g in s.segs:
            for u in g['uses']:
                if u[0] in ('D', 'L'): s.uses.setdefault(u, []).append(g['w'])
                elif u[0] == 'R': pass
                elif u[0] == 'N': s.ints.append((u[1], g['w']))
                else: s.fixedcost += s.fun[u[0]][0] * PL.BIT + g['w'] * (s.fun[u[0]][1] * STEP + (s.fun[u[0]][2] if u[0] == 'open' else 0))
        n = len(s.vals); s.var = {w: 12 * PL.BIT + w * STEP for w in s.W}; s.lit = {w: 18 * PL.BIT + w * STEP for w in s.W}
        s.P = {w: [[(b * PL.BIT + w * (st * STEP + r) + (s.lit[w] if n is not None and tg is None else s.var[w] if tg is not None else 0), d, n, s.id[('T', tg)] if tg is not None else -1)
                    for b, st, r, d, f, n, tg in ps] for ps in s.prod] for w in s.W}
        sub = lambda p: [i for i, v in enumerate(s.vals) if on(p, v[1])]
        s.sub = {p: sub(p) for p in s.idx}; s.kidsof = {p: [q for q in s.idx if q and q[:-1] == p and len(q) == len(p) + 1 and on(p, q)] for p in s.idx}
        s.bnd = {p: [] for p in s.idx}
        for i, v in enumerate(s.vals):                                # binders by the record whose names they mostly give
            for b in s.mine(i, v): s.bnd[b[0]].append(b[1:])
    def mine(s, i, v):
        out = []; k, p = v[0], v[1]
        def add(rec, vs, bits, steps, r, *what):
            vs2 = [x for x in vs if x in s.id and x in s.place]
            if not vs2: return
            g = min((s.common(vs2)), key=lambda g: g['w']); out.append((rec, i, tuple(s.id[x] for x in vs2), bits * PL.BIT + g['w'] * (steps * STEP + r), g['w'], what, g))
        if k == 'P' and p in s.idx: x = (('T', p), ('L', p, 0)); add(p, x, 14, 3, 0, 'case', v, x)
        elif k == 'L':
            g = p in s.sc.guard and v[2] == 0 and s.sc.tag(p) != 0; q = p + (v[2],); x = (('D', q), None if g else ('L', p, v[2] + 1))
            if x[0] in s.id:
                add(p, x, 14, 3, 0, 'case', v, x)
                for ch, names, r in s.chainsof(q): add(p, (*names, x[1]), 14 + 16 * len(ch) + 4 * (len(names) - 1), 1 + 2 * len(ch) + len(names) + 1, r, 'cchain', v, (*names, x[1]), ch)
            if len([j for j in s.idx[p] if j >= v[2]]) > 1 and (v[2] == 0 or v[2] in s.idx[p] or v[2] == s.sc.tag(p)): add(p, (v,), 8, 2, 0, 'let', v, (v,))
        elif k == 'D':
            us = s.uses.get(v, [])
            if p and not isinstance(p[-1], str) and p[:-1] in s.idx and (len(us) > 1 or us and us[0] > 1): add(p[:-1], (v,), 8, 2, 0, 'let', v, (v,))
        if k == 'D':
            eta = 0
            for g in s.segs:
                if v in g['new'] and g['lams'] is not None and s.count.get(v, 0) == 0: eta = 1
            for ch, names, r in s.chainsof(p): add(p, names, 16 * len(ch) + 4 + 4 * len(names) - 20 * eta, 2 * len(ch) + 1 + len(names) - 3 * eta, r, 'chain', v, names, ch)
        # the same binders with their last tail unnamed: what's inside hands back a function, and it goes to that tail
        for rec, j, vs, cost, w, what, g in list(out):
            tail = what[2][-1]
            if what[0] == 'let' or not tail or tail[0] != 'L': continue
            for (_, tp, ti, kind) in s.res:
                if tail[1] != tp or tail[2] > ti: continue
                d = ti - tail[2]; f = [(s.fun['drop'][0] + 22, s.fun['drop'][1] + 2, DROP(d), f"[{s.nm.get('drop', '#dropList')} {d}]")]
                if d == 1: f.append((*s.fun['tl'], s.nm.get('tl', '#tailList')))
                if kind == 'D':
                    if d: continue
                    f = [(*s.fun['hd'][:2], RUN['hd'], s.nm.get('hd', '#headList'))]
                b, st, r, t = min(f, key=lambda z: z[0] * PL.BIT + z[1] * STEP + z[2]); ns = what[2][:-1]; hw = s.res[0, tp, ti] if False else s.resw
                vs2 = tuple(x for x in vs if s.vals[x] != tail); com = min((h for h in s.segs if s.resseg(h)), key=lambda h: h['w'], default=g)
                out.append((rec, j, vs2 + (-1,), cost - 4 * PL.BIT - w * STEP + b * PL.BIT + hw * (st * STEP + r), w, (*what[:1], what[1], ns, *what[3:], t, 'RES'), g))
        return out
    def resseg(s, h): return any(u[0] == 'R' for u in h['uses'])
    def chainsof(s, q, deep=3):
        """openers one inside the other, from record q down first fields: (openers from the outside in, names given, run)"""
        if q not in s.idx or not deep: return
        for o, r in s.opens.items():
            a = s.opened(o, q)
            if not a: continue
            yield (o,), a, r
            if a[0] in s.id:
                for ch, names, r2 in s.chainsof(a[0][1], deep - 1): yield (o, *ch), (*names, a[1]), r + r2
    def common(s, vs):
        ups = [u for v in vs for u in s.under.get(v, [])]; com = [g for g in ups[0] if all(any(g is h for h in u) for u in ups)]
        p = vs[0][1]; r = ('D', p[:1] if p and isinstance(p[0], str) else ())
        at = [j for j, g in enumerate(com) if r in g['new']]
        return com[at[0]:] if at else com
    def relax(s, p, C, names):
        """costs of everything under record p once these values have names"""
        out = {}
        for w, c in C.items():
            c = dict(c); P = s.P[w]; var = s.var[w]
            for i in names:
                if i < 0: continue
                if var < c.get(i, 1e9): c[i] = var
            for i in s.sub[p]:
                b = c.get(i, 1e9)
                for k, d, n, tg in P[i]:
                    if d in c and (tg < 0 or tg in c):
                        x = k + c[d]
                        if x < b: b = x
                if b < 1e8: c[i] = b
            out[w] = c
        return out
    def rec(s, p, C):
        """(least cost, binders) for all the uses under record p, given what its parent offers"""
        key = (p, tuple(round(c.get(i, 1e9), 4) for w, c in C.items() for i in s.sub[p]))
        if key in s.memo2: return s.memo2[key]
        C = s.relax(p, C, ()); best = {frozenset(): 0}; heap = [(0, 0, frozenset(), ())]; tie = itertools.count(1); top = (1e9, ())
        while heap:
            g, _, S, bs = heapq.heappop(heap)
            if g >= top[0]: break
            if best[S] < g - 1e-9: continue
            s.nodes += 1; D = s.relax(p, C, S) if S else C; t = g; plan = bs
            for i in s.idx[p]:
                v = ('D', p + (i,))
                for w in s.uses.get(v, ()): t += D[w].get(s.id[v], 1e9)
            for i in s.idx[p]:
                v = ('L', p, i)
                for w in s.uses.get(v, ()): t += D[w].get(s.id[v], 1e9)
            t += s.intcost(p, S)
            if s.res and s.res[0][1] == p and -1 not in S: t += 1e9
            if t < top[0]:
                for q in s.kidsof[p]:
                    r = s.rec(q, {w: {i: c[i] for i in s.sub[q] if i in c} for w, c in D.items()}); t += r[0]; plan = plan + r[1]
                    if t >= top[0]: break
                else: top = (t, plan)
            for i, vs, k, w, what, seg in s.bnd[p]:
                if i not in D[w] or all(x in S for x in vs): continue
                H = S | frozenset(vs); h = g + k + D[w][i]
                if h < best.get(H, 1e9) - 1e-9 and h < top[0]: best[H] = h; heapq.heappush(heap, (h, next(tie), H, bs + ((what, seg),)))
        s.memo2[key] = top
        return top
    def intcost(s, p, S):
        """a number that some tag could stand for: charged where the first record with that tag is"""
        t = 0
        for n, w in s.ints:
            if s.home.get(n) == p: t += s.var[w] if s.id.get(('T', p), -1) in S else s.lit[w]
        return t
    def go(s):
        s.memo2 = {}; s.memo = {}; s.done = {}; s.lowt = {}; s.bind = {}; s.nodes = 0; s.setup(); s.home = {}
        for n, _ in s.ints:
            for v in s.vals:
                if v[0] == 'T' and s.sc.tag(v[1]) == n and v[1]: s.home.setdefault(n, v[1])
        t = s.pre_bits * PL.BIT + s.pre_steps * STEP + s.fixedcost; bs = ()
        for r in {(('D', ()))} | {v for g in s.segs for v in g['new']}:
            if r not in s.id: continue
            if r[1] in s.idx: x = s.rec(r[1], {w: {s.id[r]: s.var[w]} for w in s.W}); t += x[0]; bs += x[1]
            for w in s.uses.get(r, ()): t += s.var[w]
        return t, bs
    def lay(s, bs):
        """binders into the shape write() wants"""
        r = next((j for j, (b, _) in enumerate(bs) if b[-1] == 'RES'), None)
        if r is not None: bs = tuple((b, s.seg['kids'][0] if h is s.seg and (j == r or on(bs[r][0][2][0][1], b[1][1])) else h) for j, (b, h) in enumerate(bs))      # inside the code that takes the list back
        def f(g): return (0, tuple(b for b, h in bs if h is g), [f(k) for k in g['kids']], 0)
        return f(s.seg)
CH = "HU UH UR RU UG RH UGH URH RHU HUR HUG RHUG RHUR HUGH RHUGH RHUH HUH URHU UGHU RHURH HR RR HUHU UHUH UHU RHURHU HURH HUHUH".split()
def sets(maxh=2):
    N = ['hd', 'tl', 'U', 'drop']; out = []
    for h in [()] + [(a,) for a in CH] + (list(itertools.combinations(CH, 2)) if maxh > 1 else []):
        for o in [(), ('open',), ('openG',)] + ([('open', 'openG')] if not h else []):
            if len(h) + len(o) > maxh: continue
            for k in range(0, 3 if len(h) + len(o) < 2 else 2):
                for nm in itertools.combinations(N, k): out.append((h, nm, o))
    return sorted(out, key=lambda s: len(s[0]) + len(s[1]) + len(s[2]))
_CON = {}
def contract(key, tmpl=None):
    if key not in _CON: _CON[key] = Contract(key, tmpl)
    return _CON[key]
def sets1():
    """only sets with an opener, for templates that need one"""
    return [x for x in sets(2) if x[2]]
def search(key, maxh=2, secs=9, bit=5.5, tmpl=None, keep=5):
    c = contract(key, tmpl); PL.BIT = 5.5; fixed = c.fixed; PL.BIT = bit; t0 = time.process_time(); res = []; full = True
    for h, nm, o in (sets1() if '@open' in contract(key, tmpl).t['src'] else sets(maxh)):
        if time.process_time() - t0 > secs: full = False; break
        sv = Fast(c.sc, c.seg, helpers=h, named=nm, opens=o); t, bs = sv.go(); res.append((t, (h, nm, o), sv, bs))
    res.sort(key=lambda r: r[0]); out = []
    for t, f, sv, bs in res[:keep]:
        x = sv.write(sv.lay(bs), c.tree); PL.BIT = 5.5; l = linear(c.name, x)
        if fixed is None and l and bit == 5.5: fixed = c.fixed = l[0] - t
        PL.BIT = bit
        a = meas.score(c.name, x)['award'] if l else None
        out.append((a or 99999, l[1] if l else 0, t + fixed if bit == 5.5 and fixed else None, l[0] if l else None, f, x))
    PL.BIT = 5.5
    return out, dict(cpu=round(time.process_time() - t0, 1), sets=len(res), full=full, w=c.w, fixed=round(fixed or 0, 1))
if __name__ == "__main__":
    a = sys.argv[1:]; bit = float(a.pop(a.index("-b") + 1)) if "-b" in a else 5.5; mh = int(a.pop(a.index("-h") + 1)) if "-h" in a else 1; a = [x for x in a if x[0] != "-"]
    for key in a:
        out, info = search(key, mh, float(__import__("os").environ.get("SECS", 9)), bit); print(key, info)
        for o in out[:4]: print("  ", o[0], o[1], "model %s real %s" % (o[2] and round(o[2], 1), o[3] and round(o[3], 1)), o[4]); 
        print("     ", min(out)[5])
