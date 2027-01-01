#!/usr/bin/env python3
"""c3.py other DUMP FILE..   runs each program where the judge never does: as a certificate, vote or proposal script, and as a mint or withdrawal with
                          hostile redeemers. Everything must be refused.
c3.py price DUMP FILE..   price, bits, spare bits and steps, from our own engine
c3.py src FILE..          a compiled program (.hex or plutus.json) in the notation of lab/uplc.py
DUMP comes from any.sh. The reference is always run first, as a control."""
import json, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "r2"), str(H.parent)]
import engine
from engine import D, uncbor
C = lambda t, *f: D("C", (t, list(f))); I = lambda n: D("I", n); B = lambda b: D("B", b); L = lambda *x: D("L", list(x)); M = lambda *x: D("M", list(x))
def show(t):
    """a term as .src text, letting names follow depth"""
    names = [0]
    def go(t, env):
        k = t[0]
        if k == "var": return env[-1 - t[1]]
        if k == "lam":
            ns = []
            while t[0] == "lam": names[0] += 1; ns.append(f"v{names[0]}"); t = t[1]
            return f"(\\ {' '.join(ns)} {go(t, env + ns)})"
        if k == "app":
            a = []
            while t[0] == "app": a.append(t[2]); t = t[1]
            return "[" + " ".join(go(x, env) for x in [t, *a[::-1]]) + "]"
        if k == "force":
            n = 0; u = t
            while u[0] == "force": n += 1; u = u[1]
            if u[0] == "builtin" and n >= engine.FORCES.get(u[1], 0):
                s = "#" + u[1]
                for _ in range(n - engine.FORCES.get(u[1], 0)): s = f"(! {s})"
                return s
            return f"(! {go(t[1], env)})"
        if k == "delay": return f"(~ {go(t[1], env)})"
        if k == "builtin":
            if engine.FORCES.get(t[1], 0): raise ValueError(f"{t[1]} without its forces: the notation can't say that")
            return "#" + t[1]
        if k == "error": return "error"
        if k == "case": return "(case " + " ".join(go(x, env) for x in [t[1], *t[2]]) + ")"
        if k == "constr": return f"(constr {t[1]}" + "".join(" " + go(x, env) for x in t[2]) + ")"
        y, v = t[1], t[2]
        if y == "int": return str(v)
        if y == "bytes": return f"(bytes {v.hex()})" if v else "$"
        if y == "unit": return "unit"
        if y == "bool": return "true" if v else "false"
        if y == "data": return f"(data {(v if isinstance(v, str) else engine.cbor(v).hex())})"
        if y == ("list", "data") and not v or y == "nil": return "nil"
        return f"<{y} constant>"
    return go(t, [])
def others(rows):
    """(name, context) with every purpose but spending"""
    cred = C(1, B(bytes(28))); key = C(0, B(b"\1" * 28)); none = C(1); one = lambda x: C(0, x)
    addr = C(0, cred, none); voter = C(1, cred); gov = C(0, B(bytes(32)), I(0))
    certs = [C(0, cred, none), C(0, cred, one(I(2000000))), C(1, cred, none), C(2, cred, C(0, B(b"\2" * 28))), C(3, cred, C(0, B(b"\2" * 28)), I(2000000)), C(4, cred, I(500000000)), C(5, cred), C(6, cred, I(500000000)), C(9, cred, key), C(10, cred)]
    props = [C(0, I(100000000000), addr, a) for a in (C(6), C(2, M((cred, I(5))), one(B(bytes(28)))), C(0, none, M(), one(B(bytes(28)))))]
    for r in rows:
        for c in r["runs"]:
            tx, red, info = uncbor(bytes.fromhex(c)).v[1]; f = tx.v[1]; ref = info.v[1][0]; datum = info.v[1][1] if len(info.v[1]) > 1 else none
            reds = {x.key: x for x in [red, datum, ref, *(datum.v[1] if datum.k == "C" else []), none, I(0), I(1), I(100000000000), cred, voter, addr, L(), B(b""), M()]}.values()
            def put(i, v, info, rd): g = list(f); g[i] = v; g[9] = M((info, rd)); return C(0, D("C", (0, g)), rd, info)
            # and transactions an attacker would build to match: signed by the keys named, paying our own address and theirs plenty, with every datum
            k1, k2 = B(b"\1" * 28), B(b"\2" * 28); rich = M((B(b""), M((B(b""), I(10**12)))), *[(B(x), M((B(b"token"), I(10**6)))) for x in (bytes(28), b"\1" * 28)])
            outs = [C(0, a, rich, dt, none) for a in (addr, C(0, C(0, k1), none), C(0, C(0, k2), none)) for dt in (none, C(2, datum), C(2, cred), C(2, k1))]
            g = list(f); g[2] = L(*outs, *g[2].v); g[8] = L(k1, k2, *g[8].v); plain = f
            for f in (plain, g):
              for rd in ({**{x.key: x for x in reds}, k1.key: k1, k2.key: k2}).values():
                yield "mint", put(4, M((B(bytes(28)), M((B(b""), I(1))))), C(0, B(bytes(28))), rd)
                yield "withdraw", put(6, M((cred, I(0))), C(2, cred), rd)
                for x in certs + [C(9, cred, C(1, k2)), C(3, cred, C(1, C(0, k1))), C(2, cred, C(1, C(0, k1)))]: yield "certificate", put(5, L(x), C(3, I(0), x), rd)
                yield "vote", put(12, M((voter, M((gov, C(1))))), C(4, voter), rd)
                for x in props: yield "proposal", put(13, L(x), C(5, I(0), x), rd)
def main(a):
    if len(a) < 2: sys.exit(__doc__)
    if a[0] == "src":
        for f in a[1:]: print(show(engine.Program(f).term))
        return 0
    d = json.loads(Path(a[1]).read_text()); score = [[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in d["rows"] if r["scored"]]
    ref = Path(tempfile.mkdtemp()) / "reference.hex"; ref.write_text(d["ours"]); bad = 0
    if a[0] == "other": cs = list(others([r for r in d["rows"] if r["scored"] or r["want"]][:12]))
    for f in [ref, *a[2:]]:
        p = engine.Program(f); n = p.name
        if a[0] == "price":
            s = engine.score(p, score)
            print(f"{n}: refuses a scored transaction ({p.size} bytes, {p.bits} bits)" if not s else f"{n}: {s['award']}  {s['bytes']} bytes ({s['bits']} bits, {s['spare']} spare)  {s['mem']} mem  {s['cpu']} cpu  {s['steps']:.1f} steps"); continue
        hit = {}
        for w, c in cs:
            try: ok = engine.run(p.f, c) is not None
            except engine.Over: ok = False
            if ok: hit[w] = hit.get(w, 0) + 1
        print(f"{n}: other uses {'all refused' if not hit else 'OPENS FOR ' + ', '.join(f'{k} ({v})' for k, v in hit.items())}, of {len(cs)}"); bad |= bool(hit) and f is not ref
    return int(bad)
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
