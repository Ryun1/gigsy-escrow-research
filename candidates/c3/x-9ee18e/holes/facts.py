"""facts.py make NAME        cases/NAME-FACT.cases for every fact: the refused transactions that only FACT refuses are dropped
facts.py what NAME F.src..   price, bits, and which facts the wrong answers belong to (all cases)"""
import subprocess, sys, functools
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[3]; BIN = R / "candidates/c3/coord-f46f26/repair/target/release/refill"
FACTS = {"escrow": ["spend", "signed", "tag", "one", "wallet", "notposter", "alone", "own", "value", "plain", "winner", "nofield", "after", "strict", "start"],
         "counter": ["spend", "alone", "own", "second", "address", "value", "inline", "next"],
         "two-of-three": ["spend", "first", "second", "distinct"]}
class Bad(Exception): pass
class Ds:
    def __init__(s, name):
        L = (R / f"lab/c3/work/{name}.cases").read_text().split("\n"); n, g, k = map(int, L[0].split()); s.N = [x.split(" ") for x in L[1:n + 1]]; s.G = [list(map(int, x.split())) for x in L[n + 1:n + 1 + g]]; s.k = k; s.raw = L; s.n = n
    def con(s, i, tag=None):
        w = s.N[i]
        if w[0] != "C" or tag is not None and int(w[1]) != tag: raise Bad
        return int(w[1]), [int(x) for x in w[2:]]
    def lst(s, i):
        w = s.N[i]
        if w[0] != "L": raise Bad
        return [int(x) for x in w[1:]]
    def mp(s, i):
        w = s.N[i]
        if w[0] != "M": raise Bad
        return [int(x) for x in w[1:]]
    def num(s, i):
        w = s.N[i]
        if w[0] != "I": raise Bad
        return int(w[1])
def at(l, i):
    if i >= len(l): raise Bad
    return l[i]
def need(c, x=None, X=None):
    if not c and (X is None or X != x): raise Bad
def escrow(D, c, X):
    _, (tx, red, info) = D.con(c, 0); t = D.con(tx)[1]
    it, inf = D.con(info)
    if it != 1: need(False, "spend", X); return True
    own = inf[0]; dat = D.con(D.con(at(inf, 1))[1][0])[1]; cre, dl = at(dat, 0), at(dat, 1)
    need(cre in D.lst(t[8]), "signed", X); tag, fs = D.con(red)
    def award():
        need(len(fs) == 1, "one", X); w = at(fs, 0); wt, wf = D.con(w); ct, cf = D.con(at(wf, 0))
        need(ct == 0, "wallet", X); need(at(cf, 0) != cre, "notposter", X); need(len(D.mp(t[9])) == 2, "alone", X)
        inp = [D.con(i)[1] for i in D.lst(t[0])]; vals = [D.con(o)[1][1] for r, o in inp if r == own or X == "own"]
        for o in D.lst(t[2]):
            a, v, d, s = D.con(o)[1]
            if (a == w or X == "winner") and (v in vals or X == "value") and (X == "plain" or D.N[d] == ["C", "0"] and D.N[s] == ["C", "1"]): return True
        raise Bad
    def refund():
        need(not fs, "nofield", X); lo = D.con(D.con(t[7])[1][0])[1][0]; f = D.con(lo)[1]
        if not f: need(False, "start", X); return True
        a, b = D.num(f[0]), D.num(dl); need(a > b or a == b and X == "strict", "after", X); return True
    ps = [award] if tag == 0 else [refund] if tag == 1 else []
    if X == "tag": ps = [award, refund]
    for p in ps:
        try: return p()
        except Bad: pass
    raise Bad
def counter(D, c, X):
    _, (tx, red, info) = D.con(c, 0); t = D.con(tx)[1]; it, inf = D.con(info)
    if it != 1: need(False, "spend", X); return True
    own = inf[0]; n = D.num(D.con(at(inf, 1))[1][0]); need(len(D.mp(t[9])) == 2, "alone", X)
    outs = [D.con(o)[1] for o in D.lst(t[2])]
    for r, o in [D.con(i)[1] for i in D.lst(t[0])]:
        if r != own and X != "own": continue
        a, v = D.con(o)[1][:2]
        for j, q in enumerate(outs):
            if q[0] != a and X != "address": continue
            if X != "second" and X != "address" and sum(z[0] == a for z in outs) != 1: continue
            if q[1] != v and X != "value": continue
            dt = D.N[q[2]]
            if dt[1] != "2" and X != "inline": continue
            if X == "next" or X == "inline" and dt[1] != "2": return True
            m = D.N[int(dt[2])]
            if m[0] == "I" and int(m[1]) == n + 1: return True
    raise Bad
def two(D, c, X):
    _, (tx, red, info) = D.con(c, 0); t = D.con(tx)[1]; it, inf = D.con(info)
    if it != 1: need(False, "spend", X); return True
    ks = D.lst(D.con(at(inf, 1))[1][0]); s = D.lst(t[8]); h = [k in s for k in ks]
    if X == "first": need(any(h[1:])); return True
    if X == "second" or X == "distinct": need(any(h)); return True
    need(sum(h) >= 2); return True
O = {"escrow": escrow, "counter": counter, "two-of-three": two}
def ok(name, D, c, X=None):
    try: return bool(O[name](D, c, X))
    except (Bad, ValueError, IndexError): return False
def make(name):
    D = Ds(name); bad = 0; keep = {x: [] for x in FACTS[name]}
    for gi, g in enumerate(D.G):
        w = all(ok(name, D, c) for c in g[1:]); bad += w != bool(g[0]); 
        for x in keep:
            if g[0] or not all(ok(name, D, c, x) for c in g[1:]): keep[x].append(gi)
    print(name, len(D.G), "oracle differs on", bad)
    for x, k in keep.items():
        (H / f"cases/{name}-{x}.cases").write_text("\n".join([f"{D.n} {len(k)} {D.k}"] + D.raw[1:D.n + 1] + [D.raw[D.n + 1 + i] for i in k]) + "\n"); print(f"  {x}: {len(D.G) - len(k)} only refused by it")
def verdict(name, tokfile): return [ln.split() for ln in subprocess.run([BIN, R / f"lab/c3/work/{name}.cases", tokfile, "--verdicts"], capture_output=True, text=True).stdout.splitlines()]
def what(name, files):
    D = Ds(name)
    for f in files:
        T = H / "tmp" / (Path(f).stem + ".src"); T.write_text("\n".join(l for l in Path(f).read_text().split("\n") if l[:1] != "#")); subprocess.run([sys.executable, R / "lab/c3/cases.py", "tok", T], check=True)
        pr = subprocess.run([BIN, R / f"lab/c3/work/{name}.cases", T.with_suffix(".tok"), "--rank", "0"], capture_output=True, text=True).stdout.split()
        y = dict(z.split(":") for z in verdict(name, T.with_suffix(".tok"))[0]); cnt = {}; no = 0; ex = {}
        for g in D.G:
            got = all(y.get(str(c)) == "1" for c in g[1:])
            if got == bool(g[0]): continue
            if g[0]: no += 1; continue
            fs = [x for x in FACTS[name] if all(ok(name, D, c, x) for c in g[1:])]; k = "/".join(fs) or "several"; cnt[k] = cnt.get(k, 0) + 1; ex.setdefault(k, g[1])
        print(f"{Path(f).name}: {pr[1] if len(pr) > 1 else '?'} {pr[2] if len(pr) > 2 else ''} bits; lets out {sum(cnt.values())} {cnt}; refuses {no} good ones")
if __name__ == "__main__": (make if sys.argv[1] == "make" else what)(sys.argv[2], *([sys.argv[3:]] if sys.argv[1] == "what" else []))
