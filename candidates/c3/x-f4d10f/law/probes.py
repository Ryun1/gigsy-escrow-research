#!/usr/bin/env python3
"""probes.py: tiny programs, one per encoding or machine rule, on both the judge's machine (scalus) and the real node's (cardano-cli 11, node.py)."""
import json, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import node, tohex, uplc, engine
def nat(n):
    o = ""
    while True:
        o += f"{(128 if n > 127 else 0) | n & 127:08b}"; n >>= 7
        if not n: return o
NUM = {n: i for n, i in ((v, k) for k, v in enumerate(engine.TAGS))} if isinstance(engine.TAGS, (list, tuple)) else {n: i for i, n in engine.TAGS.items()}
# bits by hand: every letter is a 4-bit term tag
var = lambda i: "0000" + nat(i); delay = lambda t: "0001" + t; lam = lambda t: "0010" + t; app = lambda f, x: "0011" + f + x; con = lambda ty, v="": "0100" + "".join("1" + f"{x:04b}" for x in ty) + "0" + v
force = lambda t: "0101" + t; error = "0110"; bi = lambda n: "0111" + f"{NUM[n] if isinstance(n, str) else n:07b}"; many = lambda xs: "".join("1" + x for x in xs) + "0"; constr = lambda i, *a: "1000" + nat(i) + many(a); case = lambda s, *b: "1001" + s + many(b)
unit = con([3]); true = con([4], "1"); false = con([4], "0"); num = lambda n: con([0], nat(2 * n if n >= 0 else -2 * n - 1)); nil = con([7, 5, 8], "0")
def prog(t, v=(1, 1, 0), pad=True, tail=b""):
    b = "".join(map(nat, v)) + t
    if pad is True: b += "0" * (7 - len(b) % 8) + "1"
    elif pad: b += pad
    b += "0" * (-len(b) % 8); f = bytes(int(b[i:i + 8], 2) for i in range(0, len(b), 8)) + tail; n = len(f)
    return (bytes([0x40 + n]) if n < 24 else bytes([0x58, n])).hex() + f.hex()
ctx = var(1); fields = case(app(bi("unConstrData"), ctx), lam(lam(var(1))))   # the context's three fields
P = {
 "unit": prog(lam(unit)), "true": prog(lam(true)), "constr 0": prog(lam(constr(0))), "a lambda": prog(lam(lam(unit))), "a delay": prog(lam(delay(unit))), "a bare builtin": prog(lam(bi("headList"))), "a data unit, (constr 0 [])": prog(lam(con([8], "00000001" "00000010" "11011000" "01111001" ))), "error": prog(lam(error)),
 "unit, 1.0.0": prog(lam(unit), (1, 0, 0)), "unit, 0.0.0": prog(lam(unit), (0, 0, 0)), "unit, 1.2.0": prog(lam(unit), (1, 2, 0)), "case in 1.0.0": prog(lam(case(unit, unit)), (1, 0, 0)), "case in 1.1.0": prog(lam(case(unit, unit))),
 "the program isn't a lambda: a builtin": prog(app(bi("chooseUnit"), unit)), "[(force chooseUnit) unit], result is the context": prog(app(force(bi("chooseUnit")), unit)),
 "bool True, one branch": prog(lam(case(true, unit))), "bool False, one branch": prog(lam(case(false, unit))), "bool True, two": prog(lam(case(true, error, unit))), "bool False, three branches": prog(lam(case(false, unit, unit, unit))),
 "integer 0, one branch": prog(lam(case(num(0), unit))), "integer 1, one branch": prog(lam(case(num(1), unit))), "integer -1": prog(lam(case(num(-1), unit))), "integer 0, five branches": prog(lam(case(num(0), unit, error, error, error, error))),
 "list, one branch": prog(lam(case(fields, lam(lam(unit))))), "list, two": prog(lam(case(fields, lam(lam(unit)), error))), "nil, two": prog(lam(case(nil, error, unit))), "nil, one": prog(lam(case(nil, unit))), "list, three": prog(lam(case(fields, lam(lam(unit)), error, error))),
 "pair, one branch": prog(lam(case(app(bi("unConstrData"), ctx), lam(lam(unit))))), "pair, two branches": prog(lam(case(app(bi("unConstrData"), ctx), lam(lam(unit)), error))), "case on data": prog(lam(case(ctx, lam(lam(unit)), lam(unit), lam(unit), lam(unit), lam(unit)))), "case on bytes": prog(lam(case(con([1], "00000001" "00000000"), unit))), "case with no branches": prog(lam(case(unit))),
 "a builtin as the branch of a list": prog(lam(case(fields, app(app(lam(lam(lam(lam(unit)))), unit), unit)))), "constr spine into a partial builtin": prog(lam(case(app(force(bi("ifThenElse")), true), unit, unit))), "case (constr 0 true unit true) ifThenElse": prog(lam(case(constr(0, true, unit, true), force(bi("ifThenElse"))))),
 "headList without its force": prog(lam(app(lam(unit), app(bi("headList"), fields)))), "headList with it": prog(lam(app(lam(unit), app(force(bi("headList")), fields)))), "an unneeded force": prog(lam(app(lam(unit), app(force(bi("unConstrData")), ctx)))),
 "a partial builtin that can't succeed, unused": prog(lam(app(lam(unit), app(bi("addInteger"), unit)))),
 "multiIndexArray, tag 101": prog(lam(app(lam(unit), bi(101)))), "scaleValue, tag 100": prog(lam(app(lam(unit), bi(100)))), "an empty Value constant": prog(lam(app(lam(unit), con([13], "0")))), "an empty array constant": prog(lam(app(lam(unit), con([7, 12, 8], "0")))),
 "variable 0": prog(lam(app(lam(unit), var(0)))), "variable 9, unbound, run": prog(lam(app(lam(unit), var(9)))), "variable 9, unbound, not run": prog(lam(app(lam(unit), lam(var(9))))), "a free variable after unit's branch": prog(lam(case(unit, unit))),
 "two-byte variable for 1": prog(lam(app(lam(unit), "0000" "10000001" "00000000"))), "an extra byte at the end": prog(lam(unit), tail=b"\0"), "an extra 01 at the end": prog(lam(unit), tail=b"\1"),
 "nothing after a term that fills its byte": prog(lam(case(lam(delay(lam(delay(unit)))), unit)), pad=False), "early filler, bits left over": prog(lam(unit), pad="1"),
}
import re
if __name__ == "__main__":
    fit = {}   # terms that end exactly on a byte, without any padding
    for n in range(12):
        t = lam("".join(["0011", lam(unit)] if 0 else []) + "0001" * 0 + case(unit, unit) if n == 0 else lam(unit))
    t = unit
    for k in range(9):
        b = lam(app(lam(unit), "0001" * k + error if k else unit))
        if len(b) % 8 == 0: P["a term that fills its last byte, no padding"] = prog(b, pad=False); P["the same with its padding byte"] = prog(b); break
    f = H / "probes.json"; f.write_text(json.dumps([dict(name=n, hex=h) for n, h in P.items()]))
    j = json.loads(subprocess.run(["node", "--no-warnings", "--import", "./third_party/Gigsy-round3/scripts/ts-hooks.mjs", str(H / "probe.mjs"), str(f)], capture_output=True, text=True, cwd=node.R).stdout.splitlines()[-1])
    for n, h in P.items():
        r = node.run(h, node.TX["owner"][0]); r = f"yes {r[0]} {r[1]}" if isinstance(r, tuple) else "no: " + re.sub(r"\s+", " ", re.sub(r"^.*?(Script evaluation error:|Error:)", "", r, flags=re.S))[:150]
        same = r == j[n] or (r[:2] == "no" and j[n][:3] != "yes"); print(f"{'  ' if same else '!!'} {n:58} judge {j[n][:60]:62} node {r}")
