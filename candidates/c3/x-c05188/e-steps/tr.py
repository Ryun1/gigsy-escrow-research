"""trace.py FILE.src : cost of every term on both scored paths (count of evaluations, steps, builtins), printed as an outline"""
import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / "fractions"))
import price as P, uplc
from uplc import *
ctx = P.scored("escrow")
def tup(d):
    if d.k in "IB": return (d.k, d.v)
    if d.k == "C": return ("C", (d.v[0], [tup(x) for x in d.v[1]]))
    if d.k == "L": return ("L", [tup(x) for x in d.v])
    return ("M", [(tup(a), tup(b)) for a, b in d.v])
STEP = 100*.0577+16000*.0000721
def trace(t, arg):
    ex = {}; bu = {}; log = []
    def apply(f, x, site):
        if f[0] == "clo": return ev(f[1], (x, f[2]))
        if f[0] == "bi":
            need(f[2] == 0); a = [*f[3], x]
            if len(a) < ARITY[f[1]]: return ("bi", f[1], 0, a)
            r, c, m = run_builtin(f[1], a); q = m*.0577+c*.0000721; b = bu.setdefault(id(site), []); b.append((f[1], q)); log.append((f[1], round(q,2)))
            return r
        raise Fail
    def ev(t, env):
        while True:
            k = t[0]
            if k == "error": raise Fail
            ex[id(t)] = ex.get(id(t), 0) + 1
            if k == "var":
                e = env
                for _ in range(t[1]): e = e[1]
                return e[0]
            if k == "lam": return ("clo", t[1], env)
            if k == "delay": return ("del", t[1], env)
            if k == "con": return (t[1], t[2])
            if k == "builtin": return ("bi", t[1], FORCES.get(t[1], 0), [])
            if k == "force":
                v = ev(t[1], env); need(v[0] == "bi" and v[2] > 0); return ("bi", v[1], v[2]-1, v[3])
            if k == "app":
                f = ev(t[1], env); x = ev(t[2], env)
                if f[0] == "clo": t, env = f[1], (x, f[2]); continue
                return apply(f, x, t)
            if k == "constr": return ("constr", t[1], [ev(a, env) for a in t[2]])
            s = ev(t[1], env); bs = t[2]
            if s[0] == "constr": i, args = s[1], s[2]
            elif s[0] == "bool": need(len(bs) <= 2); i, args = int(s[1]), []
            elif s[0] == "int": i, args = s[1], []
            elif s[0] == "unit": need(len(bs) == 1); i, args = 0, []
            elif s[0] == "pair": need(len(bs) == 1); i, args = 0, [s[1], s[2]]
            elif s[0] == "list":
                need(len(bs) <= 2); i, args = (0, [s[1][0], ("list", s[1][1:])]) if s[1] else (1, [])
            else: raise Fail
            need(0 <= i < len(bs)); v = ev(bs[i], env)
            for a in args: v = apply(v, a, t)
            return v
    sys.setrecursionlimit(100000)
    apply(ev(t, None), ("data", arg), None)
    return ex, bu, log
def kids(t):
    k = t[0]
    if k in ("lam","force","delay"): return [t[1]]
    if k == "app": return [t[1], t[2]]
    if k == "case": return [t[1], *t[2]]
    if k == "constr": return t[2]
    return []
def short(t, env=()):
    k = t[0]
    if k == "var": return t[2]
    if k == "force": return short(t[1], env)
    if k == "builtin": return "#"+t[1]
    if k == "con": return str(t[2])
    if k == "error": return "error"
    if k == "lam":
        n=[]; 
        while t[0]=="lam": n.append(t[2]); t=t[1]
        return "(\\ "+" ".join(n)+" "+short(t)+")"
    if k == "app": return "["+short(t[1])+" "+short(t[2])+"]"
    if k == "constr": return f"(constr {t[1]} "+" ".join(map(short,t[2]))+")"
    return "(case "+" ".join(map(short, kids(t)))+")"
if __name__ == "__main__":
    src = open(sys.argv[1]).read(); t = uplc.parse(src)
    R = [trace(t, tup(c)) for r in ctx for c in r]
    memo = {}
    def tot(t, i):
        if (id(t), i) not in memo:
            ex, bu, _ = R[i]; ks = [tot(x, i) for x in kids(t)]
            memo[id(t), i] = ex.get(id(t), 0) + sum(k[0] for k in ks), sum(q for _, q in bu.get(id(t), [])) + sum(k[1] for k in ks)
        return memo[id(t), i]
    def show(t, d=0):
        a, b = tot(t,0), tot(t,1); own = [R[i][1].get(id(t), []) for i in (0,1)]
        if a[0]+b[0]==0: print(f"{'':44}{'  '*d}-- never: {short(t)[:70]}"); return
        print(f"{a[0]:4}st {a[0]*STEP+a[1]:7.1f} |{b[0]:4}st {b[0]*STEP+b[1]:7.1f} x{R[0][0].get(id(t),0)}/{R[1][0].get(id(t),0)} {P.real(t):5}b {'  '*d}{short(t)[:110]}   {' '.join(n+':'+format(q,'.1f') for n,q in own[0])} / {' '.join(n+':'+format(q,'.1f') for n,q in own[1])}")
        if P.real(t) > 24:
            for x in kids(t): show(x, d+1)
    show(t)
    for i in (0,1):
        s,b = tot(t,i); s+=2
        print("path", i, "steps", s, s*STEP, "builtins", b, "start 100/100", 5.77+.00721, "sum", s*STEP+b+5.77)
        agg={}
        for n,q in R[i][2]: agg.setdefault(n,[]).append(q)
        for n,q in sorted(agg.items()): print("   ", n, len(q), [round(x,1) for x in q])
