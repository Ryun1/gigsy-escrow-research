"""Compact UPLC notation, exact flat size, and a costed CEK evaluator.

Notation (s-expressions):
  (\\ x y body)          lambda            [f a b]              application
  (case s b0 b1 ..)     case              (constr n a b ..)    constr
  (let (x e y e2 ..) b) nested [(\\ x ..) e], in order
  (letc (x e y e2 ..) b) one (case (constr 0 e e2 ..) (\\ x y .. b))  (args can't see each other)
  #name                 builtin with its forces      ! force   ~ delay
  12  $  unit  true  false  error        integer, empty bytestring, constants
  (data HEX)            a Data constant, as CBOR
Used for exploring only. The judge (npm run cheaper) decides every score.
"""
import json, math, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent.parent
AIKEN = ROOT / "third_party/aiken-1.1.24/aiken"
V3 = json.load(open(ROOT / "third_party/Gigsy/scripts/cheaper/v3-costs.json"))

FORCES = {"headList": 1, "tailList": 1, "dropList": 1, "mkCons": 1, "ifThenElse": 1, "fstPair": 2, "sndPair": 2,
          "nullList": 1, "chooseUnit": 1, "chooseList": 2, "chooseData": 1, "trace": 1}
ARITY = {"headList": 1, "tailList": 1, "dropList": 2, "mkCons": 2, "ifThenElse": 3, "fstPair": 1, "sndPair": 1, "nullList": 1,
         "unConstrData": 1, "unListData": 1, "unMapData": 1, "unIData": 1, "unBData": 1, "iData": 1, "bData": 1, "listData": 1,
         "constrData": 2, "equalsData": 2, "equalsByteString": 2, "equalsInteger": 2, "lessThanInteger": 2,
         "lessThanEqualsInteger": 2, "subtractInteger": 2, "addInteger": 2, "lookupCoin": 3, "unValueData": 1, "valueContains": 2,
         "lessThanByteString": 2, "lessThanEqualsByteString": 2, "serialiseData": 1, "mapData": 1, "mkNilPairData": 1, "mkPairData": 2, "unionValue": 2, "insertCoin": 4, "scaleValue": 2, "valueData": 1, "chooseUnit": 2, "chooseList": 3, "mkNilData": 1}

# ---------- parse ----------
def tokens(s):
    s = re.sub(r";[^\n]*", "", s)
    return re.findall(r"[()\[\]]|[^\s()\[\]]+", s)

def read(ts):
    t = ts.pop(0)
    if t in "([":
        out = [] if t == "(" else ["APP"]
        while ts[0] not in ")]": out.append(read(ts))
        ts.pop(0); return out
    return t

def conv(x, env):
    if isinstance(x, str):
        if x in env: return ("var", len(env) - 1 - max(i for i, n in enumerate(env) if n == x), x)
        if x[0] == "#":
            t = ("builtin", x[1:]); assert x[1:] in ARITY, x
            for _ in range(FORCES.get(x[1:], 0)): t = ("force", t)
            return t
        if x[0] == "!" and len(x) > 1: return ("force", conv(x[1:], env))
        if re.fullmatch(r"-?\d+", x): return ("con", "int", int(x))
        if x == "$": return ("con", "bytes", b"")
        if x == "unit": return ("con", "unit", ())
        if x in ("true", "false"): return ("con", "bool", x == "true")
        if x == "error": return ("error",)
        raise NameError(x)
    h = x[0]
    if h == "APP":
        t = conv(x[1], env)
        for a in x[2:]: t = ("app", t, conv(a, env))
        return t
    if h == "\\":
        names = x[1:-1]; t = conv(x[-1], env + names)
        for n in reversed(names): t = ("lam", t, n)
        return t
    if h == "case": return ("case", conv(x[1], env), [conv(b, env) for b in x[2:]])
    if h == "constr": return ("constr", int(x[1]), [conv(b, env) for b in x[2:]])
    if h in ("let", "letc"):
        ns, es = x[1][0::2], x[1][1::2]
        if h == "letc": return ("case", ("constr", 0, [conv(e, env) for e in es]), [conv(["\\", *ns, x[2]], env)])
        if not ns: return conv(x[2], env)
        rest = ["let", x[1][2:], x[2]]
        return ("app", ("lam", conv(rest, env + [ns[0]]), ns[0]), conv(es[0], env))
    if h == "!": return ("force", conv(x[1], env))
    if h == "~": return ("delay", conv(x[1], env))
    if h == "data": return ("con", "data", x[1])
    raise SyntaxError(h)

def parse(src):
    ts = tokens(src); t = conv(read(ts), []); assert not ts, ts[:5]; return t

# ---------- print and encode ----------
def text(t, env=()):
    k = t[0]
    if k == "var": return env[len(env) - 1 - t[1]]
    if k == "lam": n = f"v{len(env)}"; return f"(lam {n} {text(t[1], (*env, n))})"
    if k == "app": return f"[{text(t[1], env)} {text(t[2], env)}]"
    if k in ("force", "delay"): return f"({k} {text(t[1], env)})"
    if k == "builtin": return f"(builtin {t[1]})"
    if k == "error": return "(error)"
    if k == "case": return "(case " + " ".join(text(b, env) for b in [t[1], *t[2]]) + ")"
    if k == "constr": return f"(constr {t[1]} " + " ".join(text(b, env) for b in t[2]) + ")"
    ty, v = t[1], t[2]
    return {"int": lambda: f"(con integer {v})", "bytes": lambda: f"(con bytestring #{v.hex()})", "unit": lambda: "(con unit ())",
            "bool": lambda: f"(con bool {v})", "data": lambda: f"(con data #{v})"}[ty]()

def encode(t):
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".uplc") as f:
        f.write(f"(program 1.1.0 {text(t)})"); f.flush()
        r = subprocess.run([AIKEN, "uplc", "encode", "--hex", "-c", f.name], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr)
    return r.stdout.strip()

def varint(n):
    b = 1
    while n > 127: n >>= 7; b += 1
    return 8 * b

def bits(t, at=24):
    """Bit position after t, starting from `at` (the version takes 24). Bytestrings align, so position matters."""
    k = t[0]
    if k == "var": return at + 4 + varint(t[1] + 1)
    if k in ("lam", "force", "delay"): return bits(t[1], at + 4)
    if k == "app": return bits(t[2], bits(t[1], at + 4))
    if k == "builtin": return at + 11
    if k == "error": return at + 4
    if k in ("case", "constr"):
        at = bits(t[1], at + 4) if k == "case" else at + 4 + varint(t[1])
        for b in t[2]: at = bits(b, at + 1)
        return at + 1
    ty, v = t[1], t[2]; at += 10
    if ty == "int": return at + varint(2 * v if v >= 0 else -2 * v - 1)
    if ty == "unit": return at
    if ty == "bool": return at + 1
    n = len(v) if ty == "bytes" else len(v) // 2
    at = (at // 8 + 1) * 8
    return at + 8 * (n + math.ceil(n / 255)) + 8

def size(t):
    n = bits(t) // 8 + 1       # flat pads the end to a byte, always at least one bit
    return n + (2 if n < 256 else 3) if n > 23 else n + 1

# ---------- evaluate ----------
class Fail(Exception): pass
def dsize(d):
    k, v = d
    if k == "I": return 4 + isize(v)
    if k == "B": return 4 + bsize(v)
    if k == "C": return 4 + sum(map(dsize, v[1]))
    if k == "L": return 4 + sum(map(dsize, v))
    return 4 + sum(dsize(a) + dsize(b) for a, b in v)
isize = lambda n: 1 if n == 0 else (abs(n).bit_length() - 1) // 64 + 1
bsize = lambda b: (len(b) - 1) // 8 + 1 if b else 1
def nodes(d):
    k, v = d
    if k in "IB": return 1
    if k == "C": return 1 + sum(map(nodes, v[1]))
    if k == "L": return 1 + sum(map(nodes, v))
    return 1 + sum(nodes(a) + nodes(b) for a, b in v)

FLAT = dict(headList=(83150, 32), tailList=(81663, 32), nullList=(74433, 32), fstPair=(141895, 32), sndPair=(141992, 32),
            unConstrData=(24588, 32), unListData=(25933, 32), unMapData=(24623, 32), unIData=(20744, 32), unBData=(20142, 32),
            iData=(15299, 32), bData=(11183, 32), listData=(33852, 32), constrData=(22151, 32), mkCons=(72362, 32),
            ifThenElse=(76049, 1), chooseUnit=(61462, 4), chooseList=(132994, 32), mkNilData=(7243, 32), mapData=(68246, 32), mkNilPairData=(7391, 32), mkPairData=(11546, 32))

def need(c):
    if not c: raise Fail
def run_builtin(n, a):
    """(value, cpu, mem)"""
    if n in FLAT:
        c, m = FLAT[n]
        x = a[0]
        if n == "headList": need(x[0] == "list" and x[1]); r = x[1][0]
        elif n == "tailList": need(x[0] == "list" and x[1]); r = ("list", x[1][1:])
        elif n == "nullList": need(x[0] == "list"); r = ("bool", not x[1])
        elif n == "fstPair": need(x[0] == "pair"); r = x[1]
        elif n == "sndPair": need(x[0] == "pair"); r = x[2]
        elif n == "unConstrData": need(x[0] == "data" and x[1][0] == "C"); r = ("pair", ("int", x[1][1][0]), ("list", [("data", f) for f in x[1][1][1]]))
        elif n == "unListData": need(x[0] == "data" and x[1][0] == "L"); r = ("list", [("data", f) for f in x[1][1]])
        elif n == "unMapData": need(x[0] == "data" and x[1][0] == "M"); r = ("list", [("pair", ("data", k), ("data", v)) for k, v in x[1][1]])
        elif n == "unIData": need(x[0] == "data" and x[1][0] == "I"); r = ("int", x[1][1])
        elif n == "unBData": need(x[0] == "data" and x[1][0] == "B"); r = ("bytes", x[1][1])
        elif n == "iData": need(x[0] == "int"); r = ("data", ("I", x[1]))
        elif n == "bData": need(x[0] == "bytes"); r = ("data", ("B", x[1]))
        elif n == "listData": need(x[0] == "list" and all(e[0] == "data" for e in x[1])); r = ("data", ("L", [e[1] for e in x[1]]))
        elif n == "constrData": need(x[0] == "int" and a[1][0] == "list" and all(e[0] == "data" for e in a[1][1])); r = ("data", ("C", (x[1], [e[1] for e in a[1][1]])))
        elif n == "mkCons":
            need(a[1][0] in ("list", "plist")); pair = x[0] == "pair"
            if a[1][1]: need((a[1][1][0][0] == "pair") == pair)
            elif a[1][0] == "plist": need(pair)
            r = (a[1][0], [x, *a[1][1]])
        elif n == "mkNilPairData": need(x[0] == "unit"); r = ("plist", [])
        elif n == "mkPairData": r = ("pair", x, a[1])
        elif n == "mapData": need(x[0] in ("list", "plist") and all(e[0] == "pair" for e in x[1])); r = ("data", ("M", [(e[1][1], e[2][1]) for e in x[1]]))
        elif n == "ifThenElse": need(x[0] == "bool"); r = a[1] if x[1] else a[2]
        elif n == "chooseList": need(x[0] == "list"); r = a[2] if x[1] else a[1]
        elif n == "chooseUnit": need(x[0] == "unit"); r = a[1]
        else: raise NotImplementedError(n)
        return r, c, m
    if n == "dropList":
        need(a[0][0] == "int" and a[1][0] == "list"); k = a[0][1]
        return ("list", a[1][1][max(k, 0):]), 116711 + 1957 * abs(k), 4
    if n == "equalsData":
        need(a[0][0] == a[1][0] == "data")
        return ("bool", a[0][1] == a[1][1]), 898148 + 27279 * min(dsize(a[0][1]), dsize(a[1][1])), 1
    if n == "equalsByteString":
        need(a[0][0] == a[1][0] == "bytes"); x, y = a[0][1], a[1][1]
        return ("bool", x == y), 28755 + 75 * bsize(x) if len(x) == len(y) else 30623, 1
    if n in ("lessThanEqualsInteger", "lessThanInteger", "equalsInteger", "subtractInteger", "addInteger"):
        need(a[0][0] == a[1][0] == "int"); x, y = a[0][1], a[1][1]; lo, hi = sorted((isize(x), isize(y)))
        if n == "lessThanEqualsInteger": return ("bool", x <= y), 43285 + 552 * lo, 1
        if n == "lessThanInteger": return ("bool", x < y), 44749 + 541 * lo, 1
        if n == "equalsInteger": return ("bool", x == y), 51775 + 558 * lo, 1
        return ("int", x - y if n[0] == "s" else x + y), 100788 + 420 * hi, 1 + hi
    if n in ("lessThanByteString", "lessThanEqualsByteString"):
        need(a[0][0] == a[1][0] == "bytes"); x, y = a[0][1], a[1][1]
        return ("bool", x < y if n == "lessThanByteString" else x <= y), 28999 + 74 * min(bsize(x), bsize(y)), 1
    if n == "unValueData":
        need(a[0][0] == "data" and a[0][1][0] == "M"); s = nodes(a[0][1])
        return ("value", {(c[1], t[1]): q[1] for c, m in a[0][1][1] for t, q in m[1]}), 1000 + 95933 * s + s * s, 1 + 11 * s
    if n == "lookupCoin":
        need(a[0][0] == a[1][0] == "bytes" and a[2][0] == "value"); v = a[2][1]
        depth = 0 if not v else len({c for c, _ in v}).bit_length() + max(sum(1 for k in v if k[0] == c) for c, _ in v).bit_length()
        return ("int", v.get((a[0][1], a[1][1]), 0)), 219951 + 9444 * depth, 1
    if n in ("unionValue", "scaleValue"):
        tot = lambda v: len(v[1])
        if n == "scaleValue":
            need(a[0][0] == "int" and a[1][0] == "value"); r = {k: a[0][1] * q for k, q in a[1][1].items() if a[0][1] * q}
            return ("value", r), 1000 + 277577 * tot(a[1]), 12 + 21 * tot(a[1])
        need(a[0][0] == a[1][0] == "value"); r = dict(a[0][1])
        for k, q in a[1][1].items(): r[k] = r.get(k, 0) + q
        x, y = tot(a[0]), tot(a[1]); return ("value", {k: q for k, q in r.items() if q}), 1000 + 172116 * x + 183150 * y + 6 * x * y, 24 + 21 * (x + y)
    if n == "serialiseData":
        import cbor_min
        return ("bytes", cbor_min.enc(a[0][1])), 955506 + 213312 * dsize(a[0][1]), 2
    if n == "valueContains":
        need(a[0][0] == a[1][0] == "value"); v, w = a[0][1], a[1][1]
        need(all(q >= 0 for q in (*v.values(), *w.values())))
        depth = 0 if not v else len({c for c, _ in v}).bit_length() + max(sum(1 for k in v if k[0] == c) for c, _ in v).bit_length()
        return ("bool", all(v.get(k, 0) >= q for k, q in w.items())), 213283 if depth < len(w) else 618401 + 1998 * depth + 28258 * len(w), 1
    raise NotImplementedError(n)

def evaluate(t, arg, prof=None):
    """Runs [t arg] with arg a Data value. Returns (result, mem, cpu, steps) or raises Fail."""
    st = {"steps": 1, "cpu": 100, "mem": 100}
    sys.setrecursionlimit(100000)
    def tick(k):
        st["steps"] += 1; st["cpu"] += 16000; st["mem"] += 100
        if prof is not None: prof[k] = prof.get(k, 0) + 100 * .0577 + 16000 * .0000721
    def apply(f, x):
        if f[0] == "clo": return ev(f[1], (x, f[2]))
        if f[0] == "bi":
            need(f[2] == 0); a = [*f[3], x]
            if len(a) < ARITY[f[1]]: return ("bi", f[1], 0, a)
            r, c, m = run_builtin(f[1], a); st["cpu"] += c; st["mem"] += m
            if prof is not None: prof[f[1]] = prof.get(f[1], 0) + m * .0577 + c * .0000721
            return r
        raise Fail
    def ev(t, env):
        while True:
            k = t[0]
            if k == "error": raise Fail
            tick(k)
            if k == "var":
                e = env
                for _ in range(t[1]): e = e[1]
                return e[0]
            if k == "lam": return ("clo", t[1], env)
            if k == "delay": return ("del", t[1], env)
            if k == "con": return (t[1], t[2])
            if k == "builtin": return ("bi", t[1], FORCES.get(t[1], 0), [])
            if k == "force":
                v = ev(t[1], env)
                if v[0] == "del": t, env = v[1], v[2]; continue
                need(v[0] == "bi" and v[2] > 0); return ("bi", v[1], v[2] - 1, v[3])
            if k == "app":
                f = ev(t[1], env); x = ev(t[2], env)
                if f[0] == "clo": t, env = f[1], (x, f[2]); continue
                return apply(f, x)
            if k == "constr": return ("constr", t[1], [ev(a, env) for a in t[2]])
            s = ev(t[1], env); bs = t[2]
            if s[0] == "constr": i, args = s[1], s[2]
            elif s[0] == "bool": need(len(bs) <= 2); i, args = int(s[1]), []
            elif s[0] == "int": i, args = s[1], []
            elif s[0] == "unit": need(len(bs) == 1); i, args = 0, []
            elif s[0] == "pair": need(len(bs) == 1); i, args = 0, [s[1], s[2]]
            elif s[0] == "list":
                need(len(bs) <= 2)
                i, args = (0, [s[1][0], ("list", s[1][1:])]) if s[1] else (1, [])
            else: raise Fail
            need(0 <= i < len(bs)); v = ev(bs[i], env)
            for a in args: v = apply(v, a)
            return v
    v = apply(ev(t, None), ("data", arg)) if tick("app") is None and tick("con") is None else None
    return v, st["mem"], st["cpu"], st["steps"]
