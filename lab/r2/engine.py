"""Loads a program (.src in lab/uplc.py's notation, .hex, or plutus.json) and runs it with exact Plutus V3 costs, protocol version 11.
Every builtin an Aiken contract normally uses is here; anything else stops with Unsupported, never with a wrong answer.
crosscheck.py compares this file with the judge's own machine."""
import hashlib, json, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "lab"))
import uplc
sys.setrecursionlimit(1_000_000)
class Bad(Exception): pass              # the script fails
class Over(Exception): pass             # it was stopped for taking too long
class Unsupported(Exception): pass      # the kit can't run this program
PRICE_BYTE, PRICE_MEM, PRICE_CPU = 44, 0.0577, 0.0000721
W = json.load(open(ROOT / "third_party/Gigsy/scripts/cheaper/v3-costs.json"))
assert len(W) == 350, "the judge's cost list changed length: check the table in engine.py"

# ---------- ledger data ----------
class D:
    """One Data value. k: I integer, B bytes, C (tag, fields), L list, M pairs. key compares by value; size is its memory size."""
    __slots__ = ("k", "v", "size", "key", "nodes")
    def __init__(s, k, v):
        s.k = k; s.v = v
        if k == "I": s.size = 4 + (1 if v == 0 else (abs(v).bit_length() - 1) // 64 + 1); s.key = (k, v); s.nodes = 1
        elif k == "B": s.size = 4 + ((len(v) - 1) // 8 + 1 if v else 1); s.key = (k, v); s.nodes = 1
        elif k == "M":
            z = 4; n = 1
            for a, b in v: z += a.size + b.size; n += a.nodes + b.nodes
            s.size = z; s.nodes = n; s.key = (k, *[(a.key, b.key) for a, b in v])
        else:
            f = v[1] if k == "C" else v; z = 4; n = 1
            for x in f: z += x.size; n += x.nodes
            s.size = z; s.nodes = n; s.key = (k, v[0], *[x.key for x in f]) if k == "C" else (k, *[x.key for x in f])
    def __eq__(s, o): return o.__class__ is D and s.key == o.key
    def __hash__(s): return hash(s.key)
    def __repr__(s):
        if s.k == "I": return str(s.v)
        if s.k == "B": return "#" + s.v.hex()
        if s.k == "C": return f"Constr{s.v[0]}({', '.join(map(repr, s.v[1]))})"
        if s.k == "L": return f"[{', '.join(map(repr, s.v))}]"
        return "{" + ", ".join(f"{a!r}: {b!r}" for a, b in s.v) + "}"
def from_tuple(d):
    """lab/ctx.py's tuples -> D"""
    k, v = d
    if k in "IB": return D(k, v)
    if k == "C": return D(k, (v[0], [from_tuple(x) for x in v[1]]))
    if k == "L": return D(k, [from_tuple(x) for x in v])
    return D(k, [(from_tuple(a), from_tuple(b)) for a, b in v])
def head(m, n):
    if n < 24: return bytes([m << 5 | n])
    for i, s in enumerate((1, 2, 4, 8)):
        if n < 1 << 8 * s: return bytes([m << 5 | 24 + i]) + n.to_bytes(s, "big")
def cbor(d):
    k, v = d.k, d.v
    if k == "I":
        if -(1 << 64) <= v < 1 << 64: return head(0, v) if v >= 0 else head(1, -1 - v)
        n = v if v >= 0 else -1 - v; return bytes([0xc2 if v >= 0 else 0xc3]) + cbor(D("B", n.to_bytes((n.bit_length() + 7) // 8, "big")))
    if k == "B": return head(2, len(v)) + v if len(v) <= 64 else b"\x5f" + b"".join(head(2, len(v[i:i + 64])) + v[i:i + 64] for i in range(0, len(v), 64)) + b"\xff"
    if k == "M": return head(5, len(v)) + b"".join(cbor(a) + cbor(b) for a, b in v)
    f = v[1] if k == "C" else v; l = b"\x9f" + b"".join(map(cbor, f)) + b"\xff" if f else b"\x80"
    if k == "L": return l
    t = v[0]; return head(6, 121 + t) + l if t < 7 else head(6, 1280 + t - 7) + l if t < 128 else head(6, 102) + b"\x82" + head(0, t) + l
def uncbor(b):
    p = 0
    def num(a):
        nonlocal p
        if a < 24: return a
        n = 1 << a - 24; p += n; return int.from_bytes(b[p - n:p], "big")
    def go():
        nonlocal p
        m, a = b[p] >> 5, b[p] & 31; p += 1
        def many(n):
            nonlocal p
            if a != 31: return [go() for _ in range(n)]
            r = []
            while b[p] != 255: r.append(go())
            p += 1; return r
        if m == 2:
            if a == 31: return D("B", b"".join(x.v for x in many(0)))
            n = num(a); p += n; return D("B", b[p - n:p])
        n = 0 if a == 31 else num(a)
        if m == 0: return D("I", n)
        if m == 1: return D("I", -1 - n)
        if m == 4: return D("L", many(n))
        if m == 5: x = many(2 * n); return D("M", list(zip(x[0::2], x[1::2])))
        if m == 6:
            x = go()
            if n in (2, 3): i = int.from_bytes(x.v, "big"); return D("I", i if n == 2 else -1 - i)
            if n == 102: return D("C", (x.v[0].v, x.v[1].v))
            return D("C", (n - 121 if n < 128 else n - 1280 + 7, x.v))
        raise Unsupported(f"CBOR major type {m}")
    r = go()
    if p != len(b): raise ValueError("bytes left over after a Data value")
    return r

# ---------- builtins ----------
TAGS = ("addInteger subtractInteger multiplyInteger divideInteger quotientInteger remainderInteger modInteger equalsInteger lessThanInteger lessThanEqualsInteger appendByteString consByteString "
 "sliceByteString lengthOfByteString indexByteString equalsByteString lessThanByteString lessThanEqualsByteString sha2_256 sha3_256 blake2b_256 verifyEd25519Signature appendString equalsString "
 "encodeUtf8 decodeUtf8 ifThenElse chooseUnit trace fstPair sndPair chooseList mkCons headList tailList nullList chooseData constrData mapData listData iData bData unConstrData unMapData unListData "
 "unIData unBData equalsData mkPairData mkNilData mkNilPairData serialiseData").split()
TAGS = dict(enumerate(TAGS)) | {72: "blake2b_224", 75: "andByteString", 78: "complementByteString", 81: "replicateByte", 88: "dropList", 94: "insertCoin", 95: "lookupCoin", 96: "unionValue", 97: "valueContains", 98: "valueData", 99: "unValueData", 100: "scaleValue"}
FORCES = dict(ifThenElse=1, chooseUnit=1, trace=1, fstPair=2, sndPair=2, chooseList=2, mkCons=1, headList=1, tailList=1, nullList=1, chooseData=1, dropList=1)
ARITY = dict(uplc.ARITY, multiplyInteger=2, divideInteger=2, quotientInteger=2, remainderInteger=2, modInteger=2, appendByteString=2, consByteString=2, sliceByteString=3, lengthOfByteString=1, indexByteString=2,
 sha2_256=1, sha3_256=1, blake2b_256=1, blake2b_224=1, appendString=2, equalsString=2, encodeUtf8=1, decodeUtf8=1, trace=2, chooseData=6, mapData=1, mkPairData=2, mkNilPairData=1, equalsByteString=2,
 valueData=1, valueContains=2)
uplc.ARITY.update(ARITY); uplc.FORCES.update(FORCES)      # so that .src files can name them too
UNIT = object(); MEM = 1 << 60                        # costs are kept in one integer: mem * 2^60 + cpu
C_ = [0]; STEP = 100 * MEM + 16000
LIMIT = [60_000 * 100 * MEM]                              # a run past 60,000 steps is stopped: it would be looping
MAX_MEM, MAX_CPU = 16_500_000, 10_000_000_000              # what one transaction may use on the chain
class P:
    __slots__ = ("a", "b")
    def __init__(s, a, b): s.a = a; s.b = b
class K:
    __slots__ = ("t", "xs")
    def __init__(s, t, xs): s.t = t; s.xs = xs
class Z:                                                  # a delayed term
    __slots__ = ("f", "e")
    def __init__(s, f, e): s.f = f; s.e = e
class F:                                                  # a builtin that still needs n forces
    __slots__ = ("n", "f")
    def __init__(s, n, f): s.n = n; s.f = f
class V(dict): nodes = 0
# Lists of Data (or of anything else) are Python lists; lists of pairs are Python tuples, so an empty one keeps its type.
def isz(n): return 1 if n == 0 else (abs(n).bit_length() - 1) // 64 + 1
def bsz(b): return (len(b) - 1) // 8 + 1 if b else 1
def ssz(s): return len(s.encode()) // 4
def is_(x, c):
    if x.__class__ is not c: raise Bad
    return x
def lst(x):
    if x.__class__ is not list and x.__class__ is not tuple: raise Bad
    return x
def dat(x, k):
    if x.__class__ is not D or x.k != k: raise Bad
    return x.v
def flat(i, f):
    c = W[i + 1] * MEM + W[i]
    def g(*a): C_[0] += c; return f(*a)
    return g
def pay(cpu, mem): C_[0] += mem * MEM + cpu
def _head(x):
    if x.__class__ is not list and x.__class__ is not tuple or not x: raise Bad
    return x[0]
def _tail(x):
    if x.__class__ is not list and x.__class__ is not tuple or not x: raise Bad
    return x[1:]
def _unc(x):
    if x.__class__ is not D or x.k != "C": raise Bad
    return P(x.v[0], x.v[1])
def _cons(x, l):
    if l.__class__ is tuple:
        if x.__class__ is not P or x.a.__class__ is not D or x.b.__class__ is not D: raise Bad
        return (x, *l)
    if l.__class__ is not list or x.__class__ is P or (l and l[0].__class__ is not x.__class__) or (not l and x.__class__ is not D): raise Bad
    return [x, *l]
def _alld(l):
    if l.__class__ is not list: raise Bad
    for x in l:
        if x.__class__ is not D: raise Bad
    return l
def _map(l):
    if l.__class__ is not tuple: raise Bad
    for x in l:
        if x.a.__class__ is not D or x.b.__class__ is not D: raise Bad
    return D("M", [(x.a, x.b) for x in l])
def linear(i, size, f, ty):
    a, b, m0, m1 = W[i:i + 4]
    def g(*x):
        for y in x:
            if y.__class__ is not ty: raise Bad
        n = size(*x); C_[0] += (m0 + m1 * n) * MEM + a + b * n; return f(*x)
    return g
def compare(i, size, f, ty):
    a, b, m = W[i:i + 3]
    def g(x, y):
        if x.__class__ is not ty or y.__class__ is not ty: raise Bad
        C_[0] += m * MEM + a + b * min(size(x), size(y)); return f(x, y)
    return g
def _drop(n, l):
    if n.__class__ is not int: raise Bad
    lst(l); pay(min(W[302] + W[303] * abs(n), 1 << 58), W[304]); return l[max(n, 0):]
def _eqd(a, b):
    if a.__class__ is not D or b.__class__ is not D: raise Bad
    C_[0] += W[70] * MEM + W[68] + W[69] * min(a.size, b.size); return a.key == b.key
def _eqb(a, b):
    if a.__class__ is not bytes or b.__class__ is not bytes: raise Bad
    n = bsz(a); pay(W[65] + W[66] * n if n == bsz(b) else W[64], W[67]); return a == b
def _divide(i, f, mod, either):
    """either: the sizes are taken larger first (divide, mod); otherwise a small number over a large one costs a constant (quotient, remainder)"""
    k, c00, c01, c02, c10, c11, c20, low = W[i:i + 8]; mm = W[i + 8:i + 11]
    def g(x, y):
        if x.__class__ is not int or y.__class__ is not int: raise Bad
        a, b = isz(x), isz(y); g_, l = (a, b) if a > b else (b, a); cpu = k if a < b and not either else max(low, c00 + c01 * l + c02 * l * l + c10 * g_ + c11 * g_ * l + c20 * g_ * g_)
        pay(cpu, (mm[0] + mm[1] * b) if mod else (mm[0] + mm[2] * max(mm[1], a - b)))
        if y == 0: raise Bad
        return f(x, y)
    return g
def _quot(x, y): q = abs(x) // abs(y); return q if (x < 0) == (y < 0) else -q
def _hash(i, f):
    def g(b): is_(b, bytes); pay(W[i] + W[i + 1] * bsz(b), W[i + 2]); return f(b)
    return g
def _slice(s, n, b): return b[max(s, 0):max(s, 0) + max(n, 0)]
def _bslice(s, n, b):
    if s.__class__ is not int or n.__class__ is not int or b.__class__ is not bytes: raise Bad
    pay(W[161] + W[162] * bsz(b), W[163] + W[164] * bsz(b)); return _slice(s, n, b)
def _index(b, i):
    if b.__class__ is not bytes or i.__class__ is not int: raise Bad
    pay(W[86], W[87])
    if not 0 <= i < len(b): raise Bad
    return b[i]
def _consb(i, b):
    if i.__class__ is not int or b.__class__ is not bytes: raise Bad
    n = bsz(b); pay(W[39] + W[40] * n, W[41] + W[42] * n + W[42])
    if not 0 <= i < 256: raise Bad
    return bytes([i]) + b
def _eqs(a, b):
    is_(a, str); is_(b, str); n = ssz(a); pay(W[75] + W[76] * n if n == ssz(b) else W[74], W[77]); return a == b
def _dec(b):
    is_(b, bytes); n = bsz(b); pay(W[45] + W[46] * n, W[47] + W[48] * n)
    try: return b.decode()
    except UnicodeDecodeError: raise Bad from None
def _ser(d):
    is_(d, D); pay(W[151] + W[152] * d.size, W[153] + W[154] * d.size); return cbor(d)
def _unvalue(x):
    """The node refuses a Value that isn't in the ledger's own form: sorted, no zero or empty entries, short keys."""
    m = dat(x, "M"); n = x.nodes; pay(W[341] + W[342] * n + W[343] * n * n, W[344] + W[345] * n); r = V(); last = None
    for c, ts in m:
        c = dat(c, "B"); ts = dat(ts, "M"); lt = None
        if len(c) > 32 or not ts or (last is not None and c <= last): raise Bad
        last = c
        for t, q in ts:
            t = dat(t, "B"); q = dat(q, "I")
            if len(t) > 32 or q == 0 or not -(1 << 127) <= q < 1 << 127 or (lt is not None and t <= lt): raise Bad
            lt = t; r[c, t] = q
    return r
def _depth(v):
    if not v: return 0
    n = {}
    for c, _ in v: n[c] = n.get(c, 0) + 1
    return len(n).bit_length() + max(n.values()).bit_length()
def _lookup(a, b, v):
    if a.__class__ is not bytes or b.__class__ is not bytes or v.__class__ is not V: raise Bad
    pay(W[323] + W[324] * _depth(v), W[325]); return v.get((a, b), 0)
def _contains(a, b):
    if a.__class__ is not V or b.__class__ is not V: raise Bad
    x, y = len(a), len(b); pay(W[332] if x < y else W[333] + W[334] * x + W[335] * y, W[336])
    if any(q < 0 for q in a.values()) or any(q < 0 for q in b.values()): raise Bad
    return all(a.get(k, 0) >= q for k, q in b.items())
def _vdata(v):
    is_(v, V); n = {}
    for (c, t), q in v.items(): n.setdefault(c, []).append((D("B", t), D("I", q)))
    pay(W[337] + W[338] * len(v), W[339] + W[340] * len(v)); return D("M", [(D("B", c), D("M", l)) for c, l in n.items()])
def _ite(c, a, b): return a if is_(c, bool) else b
def _unit(u, x):
    if u is not UNIT: raise Bad
    return x
def _constr(i, l):
    if i.__class__ is not int or i < 0: raise Bad
    return D("C", (i, _alld(l)))
def _cdata(d, *b): return b["CMLIB".index(is_(d, D).k)]
def _pair(a, b): return P(is_(a, D), is_(b, D))
add = lambda f: lambda i: linear(i, lambda a, b: max(isz(a), isz(b)), f, int)
BI = dict(
    addInteger=add(lambda a, b: a + b)(0), subtractInteger=add(lambda a, b: a - b)(167),
    divideInteger=_divide(49, lambda a, b: a // b, 0, 1), quotientInteger=_divide(130, _quot, 0, 0), modInteger=_divide(114, lambda a, b: a % b, 1, 1), remainderInteger=_divide(141, lambda a, b: a - b * _quot(a, b), 1, 0),
    equalsInteger=compare(71, isz, lambda a, b: a == b, int), lessThanEqualsInteger=compare(96, isz, lambda a, b: a <= b, int), lessThanInteger=compare(99, isz, lambda a, b: a < b, int),
    lessThanByteString=compare(90, bsz, lambda a, b: a < b, bytes), lessThanEqualsByteString=compare(93, bsz, lambda a, b: a <= b, bytes), equalsByteString=_eqb,
    appendByteString=linear(4, lambda a, b: bsz(a) + bsz(b), lambda a, b: a + b, bytes), appendString=linear(8, lambda a, b: ssz(a) + ssz(b), lambda a, b: a + b, str), consByteString=_consb,
    sliceByteString=_bslice, lengthOfByteString=flat(88, lambda b: len(is_(b, bytes))), indexByteString=_index, equalsString=_eqs, encodeUtf8=linear(60, ssz, str.encode, str), decodeUtf8=_dec,
    sha2_256=_hash(155, lambda b: hashlib.sha256(b).digest()), sha3_256=_hash(158, lambda b: hashlib.sha3_256(b).digest()), blake2b_256=_hash(14, lambda b: hashlib.blake2b(b, digest_size=32).digest()),
    blake2b_224=_hash(238, lambda b: hashlib.blake2b(b, digest_size=28).digest()), serialiseData=_ser, equalsData=_eqd, dropList=_drop, unValueData=_unvalue, lookupCoin=_lookup, valueContains=_contains, valueData=_vdata,
    ifThenElse=flat(84, _ite), chooseUnit=flat(37, _unit), trace=flat(173, lambda s, x: (is_(s, str), x)[1]), fstPair=flat(78, lambda p: is_(p, P).a), sndPair=flat(165, lambda p: is_(p, P).b),
    chooseList=flat(35, lambda l, a, b: b if lst(l) else a), mkCons=flat(106, _cons), headList=flat(80, _head), tailList=flat(171, _tail), nullList=flat(128, lambda l: not lst(l)), chooseData=flat(33, _cdata),
    constrData=flat(43, _constr), mapData=flat(104, _map), listData=flat(102, lambda l: D("L", _alld(l))), iData=flat(82, lambda n: D("I", is_(n, int))), bData=flat(12, lambda b: D("B", is_(b, bytes))),
    unConstrData=flat(177, _unc), unMapData=flat(183, lambda d: tuple(P(a, b) for a, b in dat(d, "M"))), unListData=flat(181, lambda d: dat(d, "L")), unIData=flat(179, lambda d: dat(d, "I")), unBData=flat(175, lambda d: dat(d, "B")),
    mkPairData=flat(112, _pair), mkNilData=flat(108, lambda u: _unit(u, [])), mkNilPairData=flat(110, lambda u: _unit(u, ())))
def _mult(a, b):
    if a.__class__ is not int or b.__class__ is not int: raise Bad
    x, y = isz(a), isz(b); pay(W[124] + W[125] * x * y, W[126] + W[127] * (x + y)); return a * b
BI["multiplyInteger"] = _mult
def curry(f, n):
    if n == 1: return f
    if n == 2: return lambda a: lambda b: f(a, b)
    if n == 3: return lambda a: lambda b: lambda c: f(a, b, c)
    return lambda a: curry(lambda *r: f(a, *r), n - 1)

# ---------- compile a term to Python closures ----------
def spine(t):
    """a builtin with exactly its forces, applied to exactly its arguments -> (name, arguments), else None"""
    a = []
    while t[0] == "app": a.append(t[2]); t = t[1]
    n = 0
    while t[0] == "force": n += 1; t = t[1]
    return (t[1], a[::-1]) if t[0] == "builtin" and n == FORCES.get(t[1], 0) and ARITY[t[1]] == len(a) else None
def constant(ty, v):
    if ty == "unit": return UNIT
    if ty == "nil": return []
    if ty == "data": return v if v.__class__ is D else uncbor(bytes.fromhex(v)) if isinstance(v, str) else from_tuple(v)
    return v
def comp(t):
    k = t[0]
    if k == "var":
        n = t[1]
        if n == 0:
            def f(e): C_[0] += STEP; return e[0]
        elif n == 1:
            def f(e): C_[0] += STEP; return e[1][0]
        elif n == 2:
            def f(e): C_[0] += STEP; return e[1][1][0]
        elif n == 3:
            def f(e): C_[0] += STEP; return e[1][1][1][0]
        else:
            def f(e):
                C_[0] += STEP
                for _ in range(n): e = e[1]
                return e[0]
        return f
    if k == "lam":
        b = comp(t[1])
        def f(e): C_[0] += STEP; return lambda x: b((x, e))
        return f
    if k == "app":
        s = spine(t)
        if s:
            g = BI[s[0]]; a = [comp(x) for x in s[1]]; c = STEP * (1 + FORCES.get(s[0], 0) + len(a))
            if len(a) == 1:
                x = a[0]
                def f(e): C_[0] += c; return g(x(e))
            elif len(a) == 2:
                x, y = a
                def f(e): C_[0] += c; return g(x(e), y(e))
            else:
                def f(e): C_[0] += c; return g(*[x(e) for x in a])
            return f
        g, x = comp(t[1]), comp(t[2])
        def f(e):
            C_[0] += STEP
            if C_[0] > LIMIT[0]: raise Over
            h = g(e); y = x(e)
            if h.__class__ is F or not callable(h): raise Bad
            return h(y)
        return f
    if k == "builtin" or k == "force":
        n = 0; u = t
        while u[0] == "force": n += 1; u = u[1]
        if u[0] == "builtin":
            if u[1] not in BI: raise Unsupported(f"builtin {u[1]}")
            left = FORCES.get(u[1], 0) - n; v = curry(BI[u[1]], ARITY[u[1]]); c = STEP * (n + 1)
            if left < 0:
                def f(e): raise Bad
                return f
            if left: v = F(left, v)
            def f(e): C_[0] += c; return v
            return f
        g = comp(t[1])
        def f(e):
            C_[0] += STEP; h = g(e)
            if h.__class__ is Z: return h.f(h.e)
            if h.__class__ is not F: raise Bad
            return F(h.n - 1, h.f) if h.n > 1 else h.f
        return f
    if k == "delay":
        g = comp(t[1])
        def f(e): C_[0] += STEP; return Z(g, e)
        return f
    if k == "con":
        v = constant(t[1], t[2])
        def f(e): C_[0] += STEP; return v
        return f
    if k == "error":
        def f(e): raise Bad
        return f
    if k == "constr":
        xs = [comp(x) for x in t[2]]; g = t[1]
        def f(e): C_[0] += STEP; return K(g, [x(e) for x in xs])
        return f
    s = comp(t[1]); bs = [comp(b) for b in t[2]]; nb = len(bs)
    def f(e):
        C_[0] += STEP; v = s(e); c = v.__class__
        if c is P:
            if nb != 1: raise Bad
            i, a = 0, (v.a, v.b)
        elif c is list or c is tuple:
            if nb > 2: raise Bad
            i, a = (0, (v[0], v[1:])) if v else (1, ())
        elif c is bool:
            if nb > 2: raise Bad
            i, a = int(v), ()
        elif c is int: i, a = v, ()
        elif c is K: i, a = v.t, v.xs
        elif v is UNIT:
            if nb != 1: raise Bad
            i, a = 0, ()
        else: raise Bad
        if not 0 <= i < nb: raise Bad
        r = bs[i](e)
        for x in a:
            if r.__class__ is F or not callable(r): raise Bad
            r = r(x)
        return r
    return f
def run(f, ctx):
    """None when the script fails, else its cost (mem * 2^60 + cpu). Raises Over when it runs away."""
    C_[0] = 100 * MEM + 100 + 2 * STEP
    try:
        g = f(None)
        if g.__class__ is F or not callable(g): return None
        r = g(ctx)
    except Bad: return None
    except RecursionError: raise Over from None
    return C_[0] if r is UNIT else None
def units(c): return c >> 60, c & MEM - 1

# ---------- load ----------
def unwrap(b):
    """strips the CBOR byte strings around the flat program"""
    while b and b[0] >> 5 == 2:
        a = b[0] & 31; n = 0 if a < 24 else 1 << a - 24; l = a if a < 24 else int.from_bytes(b[1:1 + n], "big")
        if len(b) != 1 + n + l: break
        b = b[1 + n:]
    return b
def unflat(b):
    """flat bytes -> (term, bits used)"""
    N = int.from_bytes(b, "big"); T = 8 * len(b); p = 0
    def take(n):
        nonlocal p
        p += n
        if p > T: raise ValueError("program ends early")
        return N >> T - p & (1 << n) - 1
    def word():
        r = s = 0
        while True:
            x = take(8); r |= (x & 127) << s; s += 7
            if x < 128: return r
    def raw():
        while not take(1): pass
        r = b""
        assert p % 8 == 0
        while n := take(8): r += bytes(take(8) for _ in range(n))
        return r
    def ty():
        """type tags as a list, then read as a tree"""
        l = []
        while take(1): l.append(take(4))
        def go():
            t = l.pop(0)
            if t == 7:
                t = l.pop(0)
                if t == 5: return ("list", go())
                assert t == 7 and l.pop(0) == 6; return ("pair", go(), go())
            return {0: "int", 1: "bytes", 2: "string", 3: "unit", 4: "bool", 8: "data"}[t]
        r = go(); assert not l; return r
    def val(t):
        if t == "int": n = word(); return n >> 1 if n & 1 == 0 else -(n >> 1) - 1
        if t == "bytes": return raw()
        if t == "string": return raw().decode()
        if t == "unit": return ()
        if t == "bool": return bool(take(1))
        if t == "data": return uncbor(raw())
        if t[0] == "pair": a = val(t[1]); return P(constant(t[1], a), constant(t[2], val(t[2])))
        r = []
        while take(1): r.append(constant(t[1], val(t[1])))
        return tuple(r) if t[1][0] == "pair" else r
    def many():
        r = []
        while take(1): r.append(term())
        return r
    def term():
        t = take(4)
        if t == 0: return ("var", word() - 1, "v")
        if t == 1: return ("delay", term())
        if t == 2: return ("lam", term(), "v")
        if t == 3: f = term(); return ("app", f, term())
        if t == 4: y = ty(); return ("con", y, val(y))
        if t == 5: return ("force", term())
        if t == 6: return ("error",)
        if t == 7:
            n = take(7)
            if n not in TAGS: raise Unsupported(f"builtin number {n}")
            return ("builtin", TAGS[n])
        if t == 8: i = word(); return ("constr", i, many())
        if t == 9: s = term(); return ("case", s, many())
        raise ValueError(f"unknown term tag {t}")
    v = (word(), word(), word())
    if v != (1, 1, 0): print(f"warning: program version {v}, not (1, 1, 0)", file=sys.stderr)
    t = term(); return t, p
class Program:
    """term; size (compiledCode bytes, what the judge charges); bits (None when unknown); f(ctx) through run()"""
    def __init__(s, path, title=None, params=()):
        path = Path(path); txt = path.read_text(); s.name = path.name
        if path.suffix == ".src":
            if not uplc.tokens(txt): raise ValueError("there is no program in this file, only comments")
            s.term = uplc.parse(txt); s.bits = uplc.bits(s.term); s.size = uplc.size(s.term); s.hex = None
        else:
            if path.suffix == ".json":
                vs = json.loads(txt)["validators"]; vs = [v for v in vs if (v["title"] == title if title else v["title"].endswith(".spend"))]
                if len(vs) != 1: raise ValueError(f"{path.name}: set VALIDATOR to one of {[v['title'] for v in json.loads(txt)['validators']]}")
                txt = vs[0]["compiledCode"]
            b = bytes.fromhex("".join(txt.split())); fl = unwrap(b); n = len(fl); s.hex = (head(2, n) + fl).hex(); s.size = len(s.hex) // 2; s.term, s.bits = unflat(fl)
        for x in params: s.term = ("app", s.term, ("con", "data", x))
        s.f = comp(s.term); n = s.size - (1 if s.size < 25 else 2 if s.size < 258 else 3); s.spare = 8 * n - s.bits
    def answer(s, runs):
        """1: the transaction goes through. 0: a run refuses it. 2: every run would pass, but together they need more than the chain's budget. 3: a run was stopped after 60,000 steps."""
        n = 0; over = False
        for c in runs:
            try: r = run(s.f, c)
            except Over: over = True; continue
            if r is None: return 0
            n += r
        return 3 if over else 2 if n >> 60 > MAX_MEM or n & MEM - 1 > MAX_CPU else 1
    def compiled(s): return s.hex or uplc.encode(s.term)
def score(p, ctxs):
    """average over the priced transactions (each a list of runs); None when one is refused"""
    mem = cpu = 0
    for runs in ctxs:
        for c in runs:
            try: r = run(p.f, c)
            except Over: return None
            if r is None: return None
            m, x = units(r); mem += m; cpu += x
    mem, cpu = round(mem / len(ctxs)), round(cpu / len(ctxs))
    return dict(bytes=p.size, bits=p.bits, spare=p.spare, mem=mem, cpu=cpu, steps=sum(steps(p, c) for r in ctxs for c in r) / len(ctxs), award=math.ceil(p.size * PRICE_BYTE + mem * PRICE_MEM + cpu * PRICE_CPU))
def steps(p, ctx):
    """machine steps of one run, counted the way lab/cost.py does"""
    global STEP
    old = STEP; STEP = old + (1 << 120); lim = LIMIT[0]; LIMIT[0] = 1 << 200
    try: r = run(comp(p.term), ctx)
    finally: STEP = old; LIMIT[0] = lim
    return (r >> 120) + 1
