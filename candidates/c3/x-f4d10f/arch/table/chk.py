"""chk.py [--quick] FILE.src..   prices and tests a program in the notation of lab/uplc.py plus list constants, which the fast search doesn't know:
 (ints 2 0 1)  (bools 1 0 1)  (units 3)  (rows (2 0) (1))   lists of integer, bool, unit, and list of integer.   @NAME pulls in NAME.inc.  Name = counter-x.src: the contract is the part before the first -.
Judge's rows and the uses other than spending, on the exact-cost engine (lab/r2/engine.py), from the flat bytes it writes. --quick: scored ones only."""
import sys, json, re, pickle
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[4]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab/c3"), str(R / "lab")]
import engine, uplc, c3, tohex
old = uplc.conv
def conv(x, env):
    if isinstance(x, list) and x and isinstance(x[0], str):
        if x[0] == "ints": return ("con", ("list", "int"), [int(i) for i in x[1:]])
        if x[0] == "bools": return ("con", ("list", "bool"), [i == "1" for i in x[1:]])
        if x[0] == "units": return ("con", ("list", "unit"), [()] * int(x[1]))
        if x[0] == "rows": return ("con", ("list", ("list", "int")), [[int(i) for i in r] for r in x[1:]])
    return old(x, env)
uplc.conv = conv
TY = {"int": [0], "bytes": [1], "unit": [3], "bool": [4], "data": [8]}
def ty(t): return [7, 5, *ty(t[1])] if isinstance(t, tuple) else TY[t]
def flat(t):
    o = []
    def put(n, w): o.extend(n >> i & 1 for i in range(w - 1, -1, -1))
    def nat(n):
        while True:
            put((128 if n > 127 else 0) | n & 127, 8); n >>= 7
            if not n: return
    def blob(b):
        put(1, 8 - len(o) % 8)
        for i in range(0, len(b), 255): c = b[i:i + 255]; put(len(c), 8); [put(x, 8) for x in c]
        put(0, 8)
    def val(y, v):
        if y == "int": nat(2 * v if v >= 0 else -2 * v - 1)
        elif y == "bytes": blob(v)
        elif y == "bool": put(int(v), 1)
        elif y == "data": blob(bytes.fromhex(v))
        elif isinstance(y, tuple):
            for x in v: put(1, 1); val(y[1], x)
            put(0, 1)
    def go(t):
        k = t[0]; put(tohex.TAG[k], 4)
        if k == "var": nat(t[1] + 1)
        elif k in ("lam", "force", "delay"): go(t[1])
        elif k == "app": go(t[1]); go(t[2])
        elif k == "builtin": put(tohex.NUM[t[1]], 7)
        elif k in ("constr", "case"):
            if k == "constr": nat(t[1])
            else: go(t[1])
            for b in t[2]: put(1, 1); go(b)
            put(0, 1)
        elif k == "con":
            y, v = (("list", "data"), []) if t[1] == "nil" else t[1:3]
            for x in ty(y): put(1, 1); put(x, 4)
            put(0, 1); val(y, v)
    for n in (1, 1, 0): nat(n)
    go(t); bits = len(o); put(1, 8 - len(o) % 8)
    return bytes(int("".join(map(str, o[i:i + 8])), 2) for i in range(0, len(o), 8)), bits
def rows(name):
    p = H / f".{name}.pkl"; s = R / "lab/c3/work" / f"{name}.json"
    if not p.exists() or p.stat().st_mtime < s.stat().st_mtime:
        d = json.loads(s.read_text()); rs = [r for r in d["rows"] if r["runs"]]; srt = sorted(rs, key=lambda r: not r["scored"])
        import cases; ot = cases.extra(srt)
        p.write_bytes(pickle.dumps(([(r["scored"], r["want"], r["runs"]) for r in rs], [engine.cbor(c) for c in ot])))
    return pickle.loads(p.read_bytes())
def load(f):
    s = Path(f).read_text(); s = re.sub(r";[^\n]*", "", s)
    while m := re.search(r"@([\w-]+)", s): s = s[:m.start()] + re.sub(r";[^\n]*", "", (Path(f).parent / (m[1] + ".inc")).read_text()) + s[m.end():]
    return uplc.parse(s)
def main(a):
    q = "--quick" in a; fs = [x for x in a if x[0] != "-"]; cache = {}
    for f in fs:
        n = next(k for k in "two-of-three time-lock counter escrow owner secret shop swap".split() if Path(f).name.startswith(k))
        if n not in cache: rs, ot = rows(n); cache[n] = ([(s, w, [engine.uncbor(bytes.fromhex(c)) for c in r]) for s, w, r in rs if s or not q], [] if q else [engine.uncbor(c) for c in ot])
        rs, ot = cache[n]; b, bits = flat(load(f)); h = engine.head(2, len(b)) + b; Path(f).with_suffix(".hex").write_text(h.hex() + "\n")
        p = engine.Program(Path(f).with_suffix(".hex")); assert p.bits == bits, (p.bits, bits)
        S = [r for s, _, r in rs if s]; tot = 0; st = 0; ok = True
        for r in S:
            for c in r:
                v = engine.run(p.f, c); ok &= v is not None
                if v is not None: m, x = engine.units(v); tot += m * .0577 + x * .0000721; st += engine.steps(p, c)
        run = tot / len(S); out = ref = 0
        for s, w, r in rs:
            try: g = all(engine.run(p.f, c) is not None for c in r)
            except engine.Over: g = False
            out += g and not w; ref += w and not g
        for c in ot:
            try: out += engine.run(p.f, c) is not None
            except engine.Over: pass
        print(f"{Path(f).name:28} {bits:5} bits {p.size:4} bytes {st/len(S):6.1f} steps  run {run:8.2f}  price {44*p.size+run:9.2f}  even {5.5*bits+run:9.1f} | {'scored ok' if ok else 'SCORED FAIL'}; of {len(rs)+len(ot)}: lets out {out}, refuses {ref}", flush=True)
main(sys.argv[1:])
