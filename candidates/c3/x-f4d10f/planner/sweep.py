"""sweep.py NAME [SLACK=0] [SECS=9]: every helper set, best plan of each, sorted. Bound: the best linear price so far + slack."""
import sys; from go1 import *
CH = "HU UH UR RU UG RH UGH URH RHU HUR HUG RHUG RHUR HUGH RHUGH RHUH HUH URHU UGHU RHURH HR RR HUHU UHUH UHU".split()
def sets(maxh=2):
    N = ['hd', 'tl', 'U', 'drop']; out = []
    for h in [()] + [(a,) for a in CH] + (list(itertools.combinations(CH, 2)) if maxh > 1 else []):
        for o in [(), ('open',), ('openG',)] + ([('open', 'openG')] if not h else []):
            if len(h) + len(o) > maxh: continue
            for k in range(0, 3 if len(h) + len(o) < 2 else 2):
                for nm in itertools.combinations(N, k): out.append((h, nm, o))
    return sorted(out, key=lambda s: (s != (('RHU',), (), ()), len(s[0]) + len(s[1]) + len(s[2])))
def sweep(n, slack=0, secs=9, maxh=2, c=None, quiet=False, start=None):
    c = c or Contract(n); key = n; n = c.name; t0 = time.process_time(); top = start or 1e9; res = []; nn = 0; done = True
    for h, nm, o in sets(maxh):
        if time.process_time() - t0 > secs: done = False; break
        sv = c.solver(helpers=h, named=nm, opens=o); r = sv.best(keep=12 if slack else 1, slack=slack, bound=top - c.fixed); nn += sv.nodes
        for p in r:
            if p[0] > 1e8: continue
            top = min(top, p[0] + c.fixed); res.append((p[0] + c.fixed, sv.write(p, c.tree), (h, nm, o)))
    res = sorted(x for x in res if x[0] <= top + slack + 1e-6)
    if not quiet: print(key, c.w, "fixed %.1f" % c.fixed, "nodes", nn, "cpu %.1f" % (time.process_time() - t0), "all sets" if done else "OUT OF TIME", "| best known", linear(n, meas.best(n).read_text()), meas.best(n).stem)
    return c, res
if __name__ == "__main__":
    n = sys.argv[1]; start = float(sys.argv[4]) if len(sys.argv) > 4 else linear(n.split(':')[0], meas.best(n.split(':')[0]).read_text())[0]
    c, res = sweep(n, float(sys.argv[2]) if len(sys.argv) > 2 else 0, float(sys.argv[3]) if len(sys.argv) > 3 else 9, start=start, maxh=int(sys.argv[5]) if len(sys.argv) > 5 else 2); n = c.name
    out = []
    for t, x, f in res[:400]:
        l = linear(n, x)
        if l is None: print("BROKEN", f, x); continue
        if abs(l[0] - t) > .01: print("MODEL OFF", t, l, f, x)
        out.append((meas.score(n, x)['award'], l[1], round(t, 1), f, x))
    out.sort(key=lambda z: z[:3])
    for o in out[:4]: print(" ", *o[:4], "\n    ", o[4])
