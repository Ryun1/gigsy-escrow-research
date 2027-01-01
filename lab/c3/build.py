#!/usr/bin/env python3
"""build.py LEVEL FILE.spec.. [--secs 40] [--jobs 3] [--keep 6]
Writes raw UPLC from a description of the checks alone, trying many ways to open the records and orders for the checks, and keeps the cheapest right ones:
candidates/c3/LEVEL/built/*.src. Start climb.py from those.
A .spec is a term in the notation of lab/uplc.py, for the whole body after (\\ c ..), and may also say:
  @tx.2  @red  @own  @d.0  @tag  @x.1   field 2 of the transaction, the redeemer, our own reference, field 0 of the datum, the purpose's tag, field 1 of the variable x's record
         (names: tx red info own d; outputs inputs look mint signed time redeemers fee withdrawals; any variable in scope can start one. A trailing ^ is a record's tag: @d^. A trailing & is all its fields: @d&)
  (all C1 C2 .. )        every check has to hold, in the best order; ends in unit. (seq C1 C2 ..) keeps the order. A check is
                         a true or false term, (zero N) (one N): a tag is 0 or 1, (does T): T fails or gives unit, (none L): a list is empty
  (find LIST x TEST)     fails unless some x in the list passes TEST; gives unit. It's a check by itself
  (each LIST x TEST)     fails unless every x passes
  (first LIST x TEST THEN)  the first x that passes TEST, then the check THEN, which can use x. For our own input: (first [#unListData @inputs] i [#equalsData @i.0 @own] ..)
  (never LIST x TEST)    fails if any x passes. In a (first ..), x_rest is the list after x: together they say "exactly one"
  (any LIST x TEST ELSE) fine if some x passes, or else the check ELSE decides: two ways to open. (none [#tailList L]) is "exactly one", when L can't be empty
  Anything else that gives unit or fails, like a (let ..) round one of these, needs (does ..) round it, or it's taken for a true or false term
  (alt A B ..)           any of these: the builder picks
  (if C A B)             A when C is true, else B
Example: (all (one @tag) [#equalsByteString [#sha2_256 [#unBData @red]] [#unBData @d.0]] (find [#unListData @signed] x [#equalsData x @d.1]))"""
import copy, random, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab"), str(R / "lab/c3")]
import cases, engine, uplc
NAMES = dict(tx="c.0", red="c.1", info="c.2", own="c.2.0", tag="c.2^", d="c.2.1.0", inputs="c.0.0", look="c.0.1", outputs="c.0.2", fee="c.0.3", mint="c.0.4", certs="c.0.5", withdrawals="c.0.6", time="c.0.7", signed="c.0.8", redeemers="c.0.9", data="c.0.10")
CHECKS = {"zero", "one", "does", "none", "find", "each", "first", "any", "never"}
def path(a):
    a = a[1:]; tail = a[-1] if a[-1] in "^&" else ""; a = a[:-1] if tail else a; h, *r = a.split("."); b = NAMES.get(h, h)
    if b[-1] in "^&": return b
    return ".".join([b, *r]) + tail
class Pick:
    """the choices of one layout, made up as they are asked for"""
    def __init__(s, d, rng): s.d = d; s.rng = rng; s.used = {}
    def __call__(s, key, n):
        v = s.d.get(key)
        if v is None or v >= n: v = s.rng.randrange(n)
        s.used[key] = v; return v
def expand(x, pick, at=()):
    """checks, searches and alternatives to plain terms"""
    if isinstance(x, str): return "@" + path(x) if x[0] == "@" and len(x) > 1 else x
    h = x[0]
    if h == "alt": i = pick(("alt", at), len(x) - 1); return expand(x[1 + i], pick, at + (i,))
    if h == "if": return ["case", expand(x[1], pick, at + (1,)), expand(x[3], pick, at + (3,)), expand(x[2], pick, at + (2,))]
    if h in ("all", "seq"):
        cs = list(enumerate(x[1:]))
        if h == "all":
            o = []
            while cs: o.append(cs.pop(pick(("order", at, len(o)), len(cs))))
            cs = o
        r = None
        for i, c in reversed(cs): r = check(c, r, pick, at + (i,))
        return r
    if h in CHECKS: return check(x, None, pick, at)
    return [h if isinstance(h, str) else expand(h, pick, at + (0,)), *[expand(y, pick, at + (i,)) for i, y in enumerate(x[1:], 1)]]
def check(c, k, pick, at):
    h = c[0] if isinstance(c, list) else ""; e = lambda i: expand(c[i], pick, at + (i,)); un = "unit" if k is None else k
    if h in ("all", "seq"): r = expand(c, pick, at); return r if k is None else ["case", r, k]
    if h == "zero": return ["case", e(1), un]
    if h == "one": return ["case", e(1), "error", un]
    if h == "none": return ["case", e(1), ["\\", "_", "_", "error"], un]
    if h == "does": return e(1) if k is None else ["case", e(1), k]
    if h in ("find", "each", "first", "any", "never"):
        v, t = c[2], expand(c[3], pick, at + (3,)); L = e(1); u = "_".join(map(str, at)) or "0"; g, l, r = "g" + u, "l" + u, v + "_rest" if h == "first" else "r" + u; go = ["APP", g, g, r]
        if h == "first": body = ["case", l, ["\\", v, r, ["case", t, go, check(c[4], None, pick, at + (4,))]]]
        elif h == "never": body = ["case", l, ["\\", v, r, ["case", t, go, "error"]], "unit"]
        elif h == "any": body = ["case", l, ["\\", v, r, ["case", t, go, "unit"]], check(c[4], None, pick, at + (4,))]
        else: body = ["case", l, ["\\", v, r, ["case", t, go, "unit"]]] if h == "find" else ["case", l, ["\\", v, r, ["case", t, "error", go]], "unit"]
        f = ["\\", g, l, body]
        call = ["let", [g, f], ["APP", g, g, L]] if pick(("call", at), 2) == 0 else ["APP", ["\\", g, ["APP", g, g, L]], f]
        return call if k is None else ["case", call, k]
    return ["case", expand(c, pick, at), "error", un]
def refs(x, p=()):
    """every @reference with where it is"""
    if isinstance(x, str):
        if x[0] == "@": yield p, x[1:]
        return
    for i, y in enumerate(x): yield from refs(y, p + (i,))
def get(x, p):
    for i in p: x = x[i]
    return x
def put(x, p, v):
    if not p: return v
    get(x, p[:-1])[p[-1]] = v; return x
def home(x, ps, root, early):
    """the smallest term round all of these places that isn't inside a function run again and again, unless the record starts in there"""
    m = ps[0]
    for p in ps[1:]:
        n = 0
        while n < min(len(m), len(p)) and m[n] == p[n]: n += 1
        m = m[:n]
    cut = 0; bound = root == "c"
    for n in range(len(m)):
        y = get(x, m[:n]); par = get(x, m[:n - 1]) if n else None
        if isinstance(y, list) and y[0] == "\\":
            if root in y[1:-1]: bound = True; cut = n + 1; continue
            if par and par[0] == "case" and m[n - 1] >= 2: continue           # a branch runs once
            if bound: m = m[:n]; break
    while m and not isinstance(get(x, m), str) and isinstance(get(x, m[:-1]), list) and get(x, m[:-1])[0] in ("let", "\\") and m[-1] != len(get(x, m[:-1])) - 1: m = m[:-1]
    if isinstance(get(x, m), list) and m and get(x, m[:-1])[0] == "let" and m[-1] == 1: m = m[:-1]
    for n in range(len(m) - 1, cut - 1, -1):                                   # opened earlier: round the whole check it's part of
        if not early: break
        y = get(x, m[:n])
        if isinstance(y, list) and y[0] == "case": m = m[:n]; early -= 1
    return m
def spell(e, k): return e if k == 0 else ["APP", "#tailList", e] if k == 1 else ["APP", ["APP", "#dropList", str(k)], e]
def after(fn, e, k):
    """fn applied to a list without its first k"""
    if k == 0: return ["APP", fn, e] if isinstance(fn, str) else ["APP", *fn[1:], e]
    if k == 1: return ["case", e, ["\\", "_", fn]]
    return ["APP", fn, spell(e, k)]
def layout(x, pick):
    n = [0]
    def new(a): n[0] += 1; return f"{a}{n[0]}"
    while True:
        todo = {}
        for p, r in refs(x):
            t = r[-1] if r[-1] in "^&" else ""; b = r[:-1] if t else r
            if not t and "." not in b:
                put(x, p, b); continue
            rec, i = (b, t) if t else b.rsplit(".", 1); todo.setdefault(rec, []).append((p, i if t else int(i)))
        if not todo: return x
        rec = max(todo, key=lambda r: (r.count("."), r)); us = todo[rec]; root = rec.split(".")[0]; src = "@" + rec if "." in rec else rec; U = ["APP", "#unConstrData", src]
        idx = sorted({i for _, i in us if isinstance(i, int)}); tag = any(i == "^" for _, i in us); al = any(i == "&" for _, i in us)
        if pick(("inline", rec), 3) == 0 and len(us) <= 3:
            for p, i in us:
                u = copy.deepcopy(U)
                v = ["APP", "#fstPair", u] if i == "^" else ["APP", "#sndPair", u] if i == "&" else ["case", u, ["\\", "_", "#headList"]] if i == 0 else ["APP", "#headList", ["case", u, ["\\", "_", "#tailList" if i == 1 else ["APP", "#dropList", str(i)]]]]
                x = put(x, p, v)
            continue
        h = home(x, [p for p, _ in us], root, pick(("early", rec), 4) if len(us) else 0); E = get(x, h); L = len(h); loc = {}
        for p, i in us: loc.setdefault(i, []).append(p[L:])
        # the list of fields: named, or eaten at once by the first case
        direct = not tag and not al and idx and pick(("direct", rec), 2) == 0
        t, f = new("t"), new("f"); cur, base = (f, 0)
        if direct:
            k = idx[0]; cur, base = (["APP", "#sndPair", U] if k == 0 else ["case", U, ["\\", "_", "#tailList" if k == 1 else ["APP", "#dropList", str(k)]]]), k
        wraps = []; box = [E]
        for i in loc.get("^", []): box = put(box, (0,) + i, t)
        for i in loc.get("&", []): box = put(box, (0,) + i, f)
        for j, k in enumerate(idx):
            last = j == len(idx) - 1; many = len(loc[k]) > 1; named = isinstance(cur, str)
            if named and pick(("take", rec, k), 2) == 0:                       # read it where it's needed
                for q in loc[k]: box = put(box, (0,) + q, after("#headList", cur, k - base))
                continue
            while named and k - base and pick(("walk", rec, base), 2): r = new("r"); wraps.append((cur, "_", r)); cur, base = r, base + 1
            a, r = new("a"), new("r"); wraps.append((spell(cur, k - base), a, r)); cur, base = r, k + 1
            for q in loc[k]: box = put(box, (0,) + q, a)
        E = box[0]
        for e, a, r in reversed(wraps): E = ["case", e, ["\\", a, r, E]]
        if not direct: E = ["case", U, ["\\", t, f, E]]
        x = put(x, h, E)
def text(x):
    if isinstance(x, str): return x
    if x[0] == "APP": return "[" + " ".join(map(text, x[1:])) + "]"
    return "(" + " ".join(map(text, x)) + ")"
def load(f):
    """reads a .spec, and says plainly when the brackets don't match"""
    t = Path(f).read_text(); d = 0
    for n, line in enumerate(t.splitlines(), 1):
        for c in line:
            d += (c in "([") - (c in ")]")
            if d < 0: sys.exit(f"{f}, line {n}: a bracket too many")
    if d: sys.exit(f"{f}: {d} bracket{'s' * (d > 1)} never closed")
    ts = uplc.tokens(t); x = uplc.read(ts)
    if ts: sys.exit(f"{f}: something after the end: {' '.join(ts[:5])}")
    return x
def main(a):
    o = dict(secs=40, jobs=3, keep=6); fs = []
    while a:
        w = a.pop(0)
        if w[2:] in o and w[:2] == "--": o[w[2:]] = int(a.pop(0))
        else: fs.append(w)
    if len(fs) < 2: sys.exit(__doc__)
    lev, *fs = fs; import tempfile; T = Path(tempfile.mkdtemp(prefix="c3build.", dir="/tmp")); t0 = time.time(); rng = random.Random(1); specs = [load(f) for f in fs]
    C = R / f"lab/c3/work/{lev}.cases"
    if not C.exists():
        (T / "x.src").write_text("(\\ c error)"); subprocess.run([R / "lab/c3/refill.sh", lev, str(T / "x.src"), "--rank"], cwd=R, check=True, stdout=subprocess.DEVNULL)
    seen = {}; pool = []; bad = {}; gen = 0; stale = 0
    with ThreadPoolExecutor(o["jobs"]) as ex:
        while time.time() - t0 < o["secs"] and stale < 6:
            gen += 1; new = []
            for _ in range(6000):
                if len(new) >= 200 * o["jobs"]: break
                if pool and rng.random() < .85:
                    s, d = rng.choice(pool[:40])[1:3]; d = dict(d)
                    for k in rng.sample(list(d), min(len(d), rng.choice([1, 1, 2, 3]))): d[k] = rng.randrange(6)
                    d = {k: v for k, v in d.items()}
                else: s, d = rng.randrange(len(specs)), {}
                p = Pick(d, rng); tx = "(\\ c " + text(layout(expand(copy.deepcopy(specs[s]), p), p)) + ")"
                if tx in seen: continue
                seen[tx] = 1
                try: tok = cases.tok(uplc.parse(tx))
                except Exception as e: bad[f"{type(e).__name__} {e}"] = tx; continue
                new.append((tok, s, p.used, tx))
            if not new: stale += 1; continue
            def rank(c): i, part = c; f = T / f"{gen}-{i}.tok"; f.write_text("\n".join(x[0] for x in part) + "\n"); r = subprocess.run([R / "lab/c3/refill/target/release/refill", C, f, "--rank", "15"], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-300:]; return [(l.split(), part[int(l.split()[0])]) for l in r.stdout.splitlines()]
            before = pool[0][0] if pool else 1e9; k = (len(new) + o["jobs"] - 1) // o["jobs"]
            for r in ex.map(rank, enumerate(new[i:i + k] for i in range(0, len(new), k))):
                for (_, p, b, ok), (_, s, d, tx) in r:
                    if ok == "ok": pool.append((float(p), s, d, tx, int(b)))
                    elif ok == "wrong": bad.setdefault("wrong answers", tx)
            pool.sort(key=lambda z: z[0]); pool = pool[:200]; stale = 0 if pool and pool[0][0] < before - .3 else stale + 1
    print(f"{len(seen)} layouts in {time.time() - t0:.0f}s, {gen} rounds")
    for k, tx in list(bad.items())[:3]: print("some failed:", k, "|", tx[:600] if not pool or k != "wrong answers" else tx[:200])
    if not pool: return 1
    D = R / f"candidates/c3/{lev}/built"; D.mkdir(parents=True, exist_ok=True); last = None; n = 0
    for p, s, d, tx, b in pool:
        if n >= o["keep"]: break
        if last == (p, b): continue
        last = (p, b); f = D / f"{Path(fs[s]).stem}-{p:.0f}-{b}.src"; f.write_text(tx + "\n"); print(f"{p:.1f} {b} bits {f.relative_to(R)}"); n += 1
    print(pool[0][3]); return 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
