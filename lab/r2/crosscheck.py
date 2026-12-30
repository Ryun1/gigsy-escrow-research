#!/usr/bin/env python3
"""crosscheck.py CONFIG [FILE..] [N]: is this kit's evaluator right? Runs the reference and the files on N transactions (default 1500, spread over
every suite) on the judge's own machine (Scalus, vm.mjs) and here, and compares the answer, mem and cpu of every run. Then every builtin on
its own, with awkward arguments. Needs node and third_party/Gigsy's node_modules."""
import itertools, json, random, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine, gen
from engine import D, cbor, head
def flat(t):
    """term -> compiledCode hex, for terms with int, bytes, string, unit, bool and data constants"""
    o = []
    def w(n):
        while n > 127: o.append(f"{n & 127 | 128:08b}"); n >>= 7
        o.append(f"{n:08b}")
    def raw(b):
        n = sum(map(len, o)); o.append("0" * (7 - n % 8) + "1")
        for i in range(0, len(b), 255): o.append(f"{len(b[i:i + 255]):08b}" + "".join(f"{x:08b}" for x in b[i:i + 255]))
        o.append("0" * 8)
    def go(t):
        k = t[0]; o.append(f"{'var delay lam app con force error builtin constr case'.split().index(k):04b}")
        if k == "var": w(t[1] + 1)
        elif k in ("lam", "delay", "force"): go(t[1])
        elif k == "app": go(t[1]); go(t[2])
        elif k == "builtin": o.append(f"{next(i for i, n in engine.TAGS.items() if n == t[1]):07b}")
        elif k in ("constr", "case"):
            w(t[1]) if k == "constr" else go(t[1])
            for b in t[2]: o.append("1"); go(b)
            o.append("0")
        elif k == "con":
            y, v = t[1], t[2]; o.append(f"1{dict(int=0, bytes=1, string=2, unit=3, bool=4, data=8)[y]:04b}0")
            if y == "int": w(2 * v if v >= 0 else -2 * v - 1)
            elif y == "bool": o.append(str(int(v)))
            elif y != "unit": raw(v if y == "bytes" else v.encode() if y == "string" else cbor(engine.constant(y, v)))
    for x in (1, 1, 0): w(x)
    go(t); n = sum(map(len, o)); o.append("0" * (7 - n % 8) + "1"); s = "".join(o); b = int(s, 2).to_bytes(len(s) // 8, "big"); return (head(2, len(b)) + b).hex()
def machine(rows):
    """[(hex, [argument])] -> [(passed, mem, cpu, message)]"""
    i = "".join(f"x {h} {' '.join(cbor(a).hex() for a in args)}\n" for h, args in rows)
    r = subprocess.run(["node", str(gen.HERE / "vm.mjs")], input=i, capture_output=True, text=True); l = [json.loads(x)[1:] for x in r.stdout.splitlines()]
    if len(l) != len(rows): sys.exit("the judge's machine did not finish: " + r.stderr[-500:])
    return l
def builtins():
    """(term) for every builtin over awkward constants of the right and wrong types; the result is thrown away, so only failure and cost show"""
    con = lambda y, *v: [("con", y, x) for x in v]; big = b"\x05" * 70
    from tx import value, C, I, B, L, M, h28, DEADLINE
    V1, V2 = value(5, ((b"\xab" * 28, b"t", 5), (b"\xab" * 28, b"u", 1), (b"\xcd" * 28, b"", 9))), value(4, ((b"\xab" * 28, b"t", 5),))
    ints = con("int", 0, 1, -1, 7, 255, 256, 2**63, -2**64, 2**130); byt = con("bytes", b"", b"\0", b"ab", b"ab\xff", bytes(range(9)), big); st = con("string", "", "ab", "abc", "£é", "x" * 40)
    dat = con("data", I(0), I(-2**70), B(b""), B(big), L(), L(I(1), B(b"x")), M(), M((I(1), L())), C(0), C(1, I(5), h28(1)), C(200, L()), V1, V2, value(0), M((B(b""), M())), M((B(b"b"), M((B(b""), I(1)))), (B(b"a"), M((B(b""), I(1))))), M((B(b""), M((B(b""), I(1)), (B(b""), I(1))))))
    b = lambda n: ("builtin", n); ap = lambda f, *x: ap(("app", f, x[0]), *x[1:]) if x else f
    def full(n):
        t = b(n)
        for _ in range(engine.FORCES.get(n, 0)): t = ("force", t)
        return t
    cd = [ap(full("unConstrData"), d) for d in dat[8:11]]; ls = [ap(full("unListData"), d) for d in dat[4:6]]; ms = [ap(full("unMapData"), d) for d in dat[6:8]]; un = con("unit", ()); bo = con("bool", True, False)
    vals = [ap(full("unValueData"), d) for d in dat[11:]]; al = [ints[1], byt[2], st[1], dat[9], cd[1], ls[0], ls[1], ms[0], ms[1], un[0], bo[0]]; two = "addInteger subtractInteger multiplyInteger divideInteger quotientInteger remainderInteger modInteger equalsInteger lessThanInteger lessThanEqualsInteger".split()
    ty = {n: (ints, ints) for n in two} | {n: (byt, byt) for n in "appendByteString equalsByteString lessThanByteString lessThanEqualsByteString".split()} | {n: (byt,) for n in "sha2_256 sha3_256 blake2b_256 blake2b_224 lengthOfByteString decodeUtf8".split()} | dict(
        consByteString=(ints, byt), sliceByteString=(con("int", -1, 0, 1, 9, 100), con("int", -1, 0, 3, 100), byt), indexByteString=(byt, ints[:6]), appendString=(st, st), equalsString=(st, st), encodeUtf8=(st,), ifThenElse=(bo, al[:2], al[:2]), chooseUnit=(un, al), trace=(st, al[:2]),
        fstPair=(cd,), sndPair=(cd,), chooseList=(ls + ms, al[:2], al[:2]), mkCons=(al, ls + ms), headList=(ls + ms,), tailList=(ls + ms,), nullList=(ls + ms,), constrData=(ints[:5], ls + ms), mapData=(ls + ms,), listData=(ls + ms,), iData=(ints,), bData=(byt,), equalsData=(dat, dat),
        mkPairData=(dat[:3], dat[:3]), mkNilData=(un,), mkNilPairData=(un,), serialiseData=(dat,), dropList=(con("int", -5, 0, 1, 2, 9, 2**40), ls + ms), unValueData=(dat,), lookupCoin=([byt[0], *con("bytes", b"\xab" * 28)], [byt[0], *con("bytes", b"t")], vals), valueContains=(vals, vals), valueData=(vals,),
        chooseData=(dat, *[[x] for x in al[:5]]), unConstrData=(dat,), unMapData=(dat,), unListData=(dat,), unIData=(dat,), unBData=(dat,))
    miss = set(engine.BI) - set(ty); assert not miss, miss
    r = []
    for n, dims in ty.items():
        for a in itertools.product(*dims): r.append((n, ap(full(n), *a)))
        for a in itertools.product(al, repeat=min(len(dims), 2)): r.append((n + " (wrong types)", ap(full(n), *a, *[al[0]] * (len(dims) - 2))))
        f = engine.FORCES.get(n, 0); r.append((n + " (one force short)", ap(("force", b(n)) if f == 2 else b(n), *[d[0] for d in dims]))) if f else r.append((n + " (one force too many)", ap(("force", b(n)), *[d[0] for d in dims])))
    v = lambda i: ("var", i, "v"); al += [v(0), ("constr", 0, []), ("constr", 1, [ints[1]]), ("delay", un[0]), cd[0], ints[2], ints[0], bo[1], dat[3]]
    for s in al:      # case and application of every kind of value
        for k in range(4): r.append(("case", ("case", s, [un[0]] * k))); r.append(("case", ("case", s, [("lam", un[0], "v")] * k))); r.append(("case", ("case", s, [("lam", ("lam", un[0], "v"), "v")] * k)))
        r += [("force", ("force", s)), ("apply", ("app", s, un[0]))]
    return r
def main(a):
    n = int(a.pop()) if a and a[-1].isdigit() else 1500
    if not a: sys.exit(__doc__)
    cfg = gen.load_config(a[0]); ps = [gen.reference(cfg)] + [engine.Program(f) for f in a[1:]]; ps[0].name = "the reference"; S = gen.suites(cfg); rc = 0
    pick = [s.case(random.Random(i).randrange(s.full)) for i in range(n) for s in [S[i % len(S)]]]; ctxs = [c for t in pick for c in t.runs()]
    for p in ps:
        # parameters, if any, are inside the term, so the term itself is what is sent
        try: h = flat(p.term)
        except KeyError: h = p.hex
        if p.hex and not cfg.PARAMS and h != p.hex: h = p.hex
        got = machine([(h, [c]) for c in ctxs]); bad = 0
        for c, g in zip(ctxs, got):
            try: r = engine.run(p.f, c)
            except engine.Over: continue
            if (r is not None) != g[0] or (r is not None and engine.units(r) != (g[1], g[2]) and g[2] < 1 << 50):      # beyond that both only mean 'far too dear'
                bad += 1
                if bad < 4: print("   here", r and engine.units(r), "judge", g)
        print(f"{p.name}: {len(ctxs)} runs, {sum(bool(g[0]) for g in got)} pass, {bad} disagreements with the judge's machine"); rc |= bad > 0
    T = builtins(); got = machine([(flat(("lam", ("app", ("lam", ("con", "unit", ()), "v"), t), "v")), [D("I", 0)]) for _, t in T]); bad = {}; lax = 0
    for (name, t), g in zip(T, got):
        try: r = engine.run(engine.comp(("lam", ("app", ("lam", ("con", "unit", ()), "v"), t), "v")), D("I", 0))
        except Exception as e: r = repr(e)
        if r is None and g[0] and name.split()[0] in ("constrData", "listData", "mapData"): lax += 1; continue
        if (r is not None) != g[0] or (r is not None and (isinstance(r, str) or engine.units(r) != (g[1], g[2]))): bad.setdefault(name, []).append((t, r if r is None or isinstance(r, str) else engine.units(r), g))
    print(f"builtins and case: {len(T)} terms, {sum(map(len, bad.values()))} disagreements" + (f" ({lax} more where the judge takes an empty list of the wrong type; a node refuses that by its types, and so does this kit)" if lax else "")); rc |= bool(bad)
    for k, v in bad.items(): print(f"   {k}: {len(v)}, e.g. {str(v[0][0])[:260]}\n      here {v[0][1]}, judge {v[0][2]}")
    return rc
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
