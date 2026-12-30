"""beam.py SECONDS WIDTH SLACK FILE..: rewrite search. Writes best-*.src here."""
import time, pickle, multiprocessing as mp, sys
sys.path.insert(0,str(__import__("pathlib").Path(__file__).resolve().parents[1]/"auto")); from rw import *
S = None; import os; WILD = float(os.environ.get('WILD', '.12'))
def init():
    global S
    base = suite(1500, 11); keep = [x for x in base if x[1]][:120] + [x for x in base if not x[1]]
    S = keep; from exactcases import cases; S = cases() + S
def smooth(b, rt): return 5.5 * b + rt
def good(f):
    for i, (runs, w) in enumerate(S):
        if allowed(f, runs) != w:
            if i > 8: S.insert(0, S.pop(i))
            return False
    return True
def expand(job):
    (hist, t), lim, seen, end = job; t = uniq(t); out_ = []; mine = set(); n = 0
    for why, u in neighbours(t, WILD):
        if time.time() > end: break
        try: u = uniq(u); b = bitsof(u)
        except NameError: continue
        if 5.5 * b + 2700 > lim: continue
        k = hash(key(u))
        if k in seen or k in mine: continue
        mine.add(k); n += 1
        try: f = comp(u); rt = runtime(f)
        except KeyError: continue
        if rt is None or smooth(b, rt) > lim or not good(f): continue
        out_.append((smooth(b, rt), award(b, rt), b, rt, (*hist, why), u))
    return out_, mine, n
if __name__ == "__main__":
    secs, width, slack = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); t0 = time.time()
    pool = []
    for p in sys.argv[4:]:
        t = uniq(named(cost.load(p))); b = bitsof(t); rt = runtime(comp(t)); pool.append((smooth(b, rt), award(b, rt), b, rt, (Path(p).stem,), t))
        print(f"start {Path(p).name}: {b} bits rt {rt:.1f} smooth {smooth(b, rt):.1f} award {award(b, rt):.1f}")
    best = min(x[0] for x in pool); bestA = min(x[1] for x in pool); seen = {hash(key(x[5])) for x in pool}; allp = list(pool); done = set(); r = 0
    with mp.get_context("fork").Pool(1, init) as P_:
        while time.time() - t0 < secs:
            todo = [x for x in sorted(allp, key=lambda x: x[0]) if hash(key(x[5])) not in done][:width]
            if not todo: break
            res = P_.imap_unordered(expand, [((x[4], x[5]), best + slack, seen if r < 40 else set(), t0 + secs) for x in todo]); n = 0
            for o, m, c in res:
                n += c; seen |= m
                for x in o:
                    allp.append(x)
                    if x[1] < bestA - 1e-6 or x[0] < best - 1e-6:
                        print(f"  {time.time()-t0:5.0f}s smooth {x[0]:.1f} award {x[1]:.1f} bits {x[2]} rt {x[3]:.1f} {' '.join(x[4][-6:])}", flush=True)
                        (Path(__file__).parent / f"best-{math.ceil(x[1])}-{x[2]}.src").write_text(show(x[5]) + "\n")
                    best = min(best, x[0]); bestA = min(bestA, x[1])
            done |= {hash(key(x[5])) for x in todo}; allp = sorted(allp, key=lambda x: x[0])[:3000]; r += 1
            print(f"round {r}: {time.time()-t0:.0f}s tested {n} pool {len(allp)} best smooth {best:.1f} award {bestA:.1f}", flush=True)
    pickle.dump(allp[:400], open(Path(__file__).parent / "pool.pkl", "wb"))
