"""weights of each template's segments, by marking them and running; then fixed costs, so that price = model exactly"""
import sys, json; from plan import *; from contracts import *; import meas, time
from meas import uplc, engine
def todata(d):
    k, v = d.k, d.v
    if k == "C": return ("C", (v[0], [todata(x) for x in v[1]]))
    if k == "L": return ("L", [todata(x) for x in v])
    if k == "M": return ("M", [(todata(a), todata(b)) for a, b in v])
    return (k, v)
def prof(n, src):
    t = uplc.parse(src); out = {}; m = c = st = 0; N = 0
    for runs in meas.ctxs(n):
        N += 1
        for r in runs: _, a, b, s = uplc.evaluate(t, todata(r), out); m += a; c += b; st += s
    return {k: v / N for k, v in out.items()}, m / N, c / N, st / N
def linear(n, src):
    """price before rounding up to whole bytes"""
    p = meas.P(src); m = c = st = 0; cs = meas.ctxs(n)
    for runs in cs:
        for x in runs:
            r = engine.run(p.f, x)
            if r is None: return None
            a, b = engine.units(r); m += a; c += b
    return p.bits * BIT + (m * MEM + c * CPU) / len(cs), p.bits, p.size
def top(tr):
    if isinstance(tr, dict): return tr
    if isinstance(tr, list):
        for x in tr[1:]:
            r = top(x)
            if r: return r
def plain(sv):
    sv.memo = {}; sv.done = {}; sv.lowt = {}; sv.nodes = 0
    def go(seg, G):
        for v in seg['new']: G |= sv.bit(v)
        return (0, (), [go(k, G) for k in seg['kids']], G)
    return go(sv.seg, 0)
def total(sv, plan):
    """the model's price of a plan's holes and binders, summed again from scratch"""
    def go(seg, pl):
        _, bs, kids, G = pl; c = sv.costs(G, seg['w']); t = pl[4] if len(pl) > 4 else 0
        for u in seg['uses']: t += c[sv.id[u]] if u[0] in ('D', 'L') else 18 * BIT + seg['w'] * STEP if u[0] == 'N' else sv.fun[u[0]][0] * BIT + seg['w'] * sv.fun[u[0]][1] * STEP
        return t + sum(go(k, p) for k, p in zip(seg['kids'], kids))
    return go(sv.seg, plan)
class Contract:
    def __init__(s, n, t=None):
        s.key = n; t = t or T[n]; n = n.split(':')[0]
        s.name = n; s.t = t; s.sc = Schema({**TAGS, **t.get('tags', {})}, t['guard'])
        if 'like' in t: s.w = Contract(t['like']).w; s.tree = template(t['src'], s.w); s.seg = top(s.tree); s.fixed = None; return
        if 'given' in t: s.w = {'1': 1, **t['given']}; s.tree = template(t['src'], s.w); s.seg = top(s.tree); s.fixed = None; return
        names = sorted(set(re.findall(r"\(SEGL? (\w+)", t['src']))); s.w = {x: 1 for x in names}
        tr = template(t['src'], s.w); sv = Solver(s.sc, top(tr)); p = plain(sv)
        for x in [x for x in names if x != "1"]:
            sv.mark = x; s.w[x] = prof(n, sv.write(p, tr))[0]["delay"] / STEP / tr_count(top(tr), x)
        s.tree = template(t['src'], s.w); s.seg = top(s.tree); sv = Solver(s.sc, s.seg); p = plain(sv)
        s.plain = sv.write(p, s.tree); s.fixed = linear(n, s.plain)[0] - total(sv, p)
    def solver(s, **k): return Solver(s.sc, s.seg, **k)
def tr_count(seg, x): return (seg['wn'] == x) + sum(tr_count(k, x) for k in seg['kids'])
if __name__ == "__main__":
    for n in sys.argv[1:] or T:
        t0 = time.process_time(); c = Contract(n); sv = c.solver(); r = sv.best(keep=3, slack=40)
        print(n, c.w, "fixed", round(c.fixed, 1), "plain", linear(n, c.plain), "best known", linear(n, meas.best(n).read_text()))
        for p in r:
            x = sv.write(p, c.tree); print("  model %.2f measured %s award %s" % (p[0] + c.fixed, linear(n, x), (meas.score(n, x) or {}).get('award')), sv.nodes, round(time.process_time() - t0, 2)); print("   ", x)
