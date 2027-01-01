"""plan.py's search made exact and small: the transaction's subtree and the rest (context, redeemer, info, datum) never help each other, so each is solved by itself
and their sum is a perfect guide for the whole. python orders.py SLACK HELPERS..   bits counted against 1,463."""
import heapq, sys, itertools, time
from pathlib import Path
import plan6 as plan
from plan6 import F, PAR, WAY, access, nm, P, program, fixed, final
TX = {"txd", "time", "low", "bnd"}; TXN = TX | {c for r in TX for c in F[r]} | {(r, i) for r in TX for i in range(12)}
def tidy(env): return plan.tidy(env)
def useful(n, env): return any(n in WAY[w] for w in plan.WANT if w not in env) or n in plan.WANT or n in ("sig", ("txd", 9))
CO = {}
def ops(env, st, H, part=None):
    k = (env, st, H)
    if k not in CO:
        out = []
        for c, t, e, s in plan.ops(env, st, H):
            new = [x for x in s if x not in st] or [x for x in e if x not in env]
            if "_tag" in s or any(useful(x, env) for x in new) or len(e) != len(env) or len(s) < len(st): out.append((c, t, tidy(e), s))
        CO[k] = out
    return CO[k]
def cost(part, env, H):
    A = access(env, H); g = lambda n: A.get(n)[0]
    if part == "TX":
        c = g("ins") + g("outs") + g(("low", 1)) + g("start") + min(6 + g(("txd", 8)), 8 + g("sig") + g(("txd", 9)))
    else:
        if not {"tag", "fs"} <= env: return None
        c = 2 * g("cre") + g("own") + g(("dat", 1))
    return c if c < 10**5 else None
SUB = {}; CAP = [10**6]
def quick(part, s, H):
    """a floor by looking: a value not named yet costs a lambda and a variable, or its text from what is named"""
    env, st = s; A = access(env, H); t = 4 * len(st)
    def v(n): return 12 if n in env or n in st else min(16, A.get(n)[0])
    if part == "TX":
        b = v("bnd") + (16 if H & {"F", "FO"} else 21 + A.N()[0])
        return t + v("ins") + v("outs") + v(("low", 1)) + b + 6 + (12 if ("txd", 8) in env or ("txd", 8) in st else 14)
    return t + 2 * v("cre") - (4 if "cre" not in env and "cre" not in st else 0) + v("own") + v(("dat", 1)) + (0 if "tag" in env or "tag" in st else 41)
def split(env, st):
    return (frozenset(x for x in env if x in TXN), tuple(x for x in st if x in TXN)), (frozenset(x for x in env if x not in TXN), tuple(x for x in st if x not in TXN))
def least(part, s, H):
    """the fewest bits from here for one part alone"""
    k = (part, s, H)
    if k in SUB: return SUB[k]
    q = [(0, 0, s, 0)]; g = {s: 0}; n = itertools.count(1); done = set(); best = CAP[0]
    while q:
        d, _, x, _ = heapq.heappop(q)
        if d >= best: break
        if x in done: continue
        done.add(x); d = g[x]
        if (part, x, H) in SUB: best = min(best, d + SUB[part, x, H]); continue
        if not x[1]:
            c = cost(part, x[0], H)
            if c is not None: best = min(best, d + c)
        for c, t, e, st in ops(*x, H):
            z = split(e, st)[part != "TX"]
            if z not in done and d + c < g.get(z, 10**6):
                f = d + c + quick(part, z, H)
                if f < best: g[z] = d + c; heapq.heappush(q, (f, next(n), z, 0))
    SUB[k] = best; return best
def floor(env, st, H):
    a, b = split(env, st)
    seen = any(x in TXN for x in st) or any(x in TXN for x in env)
    t = least("TX", a, H) if seen else min(least("TX", (frozenset(), z), H) for z in ((("txd",), ("ins", ("txd", 1))) if H & {"D", "T"} else (("txd",),))) if ("ctx" in env or ("ctx", 0) in env or st == ("ctx",)) else 10**6
    return t + least("CI", b, H)
def base(H):
    """what doesn't depend on the order: fixed text and the two uses of N"""
    return fixed(H)
def orders(H, slack, cap=3000, secs=100, against=1463):
    H = frozenset(H); s0 = (frozenset(), ("ctx",)); b = base(H); low = b + floor(*s0, H); LIM = (against or low) + slack - b; out = []; t0 = time.time(); seen = 0; best = {}
    if b + floor(*s0, H) > LIM + b: return low, out, 0
    def walk(s, d, text):
        nonlocal seen; seen += 1
        if len(out) >= cap or time.time() - t0 > secs: return
        env, st = s
        if not st:
            f = final(env, H)
            if f and d + f[0] <= LIM + (b - fixed(H)): out.append((d + f[0] + fixed(H), text.replace("%s", f[1])))
        for c, t, e, s2 in ops(env, st, H):
            if d + c + floor(e, s2, H) <= LIM: walk((e, s2), d + c, text.replace("%s", t))
    walk(s0, 0, "%s"); return low, out, seen
if __name__ == "__main__":
    if sys.argv[1] == "least":
        for h in sys.argv[2:]:
            H = frozenset(h.split("+")); SUB.clear(); plan.ACC.clear(); CO.clear(); s0 = (frozenset(), ("ctx",)); f = base(H); LIM = 1469      # a sum above LIM isn't worked out
            CAP[0] = LIM - f - 128; c = least("CI", s0, H)
            if c >= CAP[0]: print(9999, h, "fixed", f, flush=True); continue
            CAP[0] = LIM - f - c + 1; x = floor(*s0, H) - least("CI", s0, H); print(f + c + x if x < CAP[0] else 9999, h, "fixed", f, "context, info, datum, redeemer", c, "transaction", x, flush=True)
        sys.exit()
    sl = int(sys.argv[1]); CTX = P.scored("escrow")
    for h in sys.argv[2:]:
        rel = h[0] == "+"; h = h.lstrip("+"); H = h.split("+"); t = time.time(); low, out, seen = orders(H, sl, against=None if rel else 1463); res = {}
        for b, body in out:
            src = program(body, H)
            if src not in res: res[src] = P.price(src, CTX)
        ok = sorted((r[2], r[0], r[1], s) for s, r in res.items() if r)
        print(f"{h:14} least {low:5}  orders {len(res):5} run {len(ok):5} {time.time() - t:5.1f}s ", "  ".join(f"{p:.2f} ({b}, {u:.1f})" for p, b, u, _ in ok[:4]), flush=True)
        if ok: Path(f"o-{h}.src").write_text(ok[0][3] + "\n")
