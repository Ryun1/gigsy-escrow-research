#!/usr/bin/env python3
"""probes2.py: rules law/probes.py left out, on the judge's machine and on cardano-cli's own (offline). Writes only here."""
import json, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; LAW = H.parents[1] / "x-f4d10f/law"; sys.path.insert(0, str(LAW))
from probes import *
import node
def by(b): return con([1], raw(b))
class A: pass
# strings of bits with alignment: built as a list so that position is known
def flatbits(parts):
    o = "0000000100000001" "00000000"
    for p in parts:
        if isinstance(p, bytes):
            k = 8 - len(o) % 8; o += "0" * (k - 1) + "1"
            if p: o += f"{len(p):08b}" + "".join(f"{x:08b}" for x in p)
            o += "00000000"
        else: o += p
    o += "0" * (7 - len(o) % 8) + "1"; f = bytes(int(o[i:i + 8], 2) for i in range(0, len(o), 8)); n = len(f)
    return (bytes([0x40 + n]) if n < 24 else bytes([0x58, n])).hex() + f.hex()
F = lambda n, k=1: force(F(n, k - 1)) if k else bi(n)
ap = lambda f, *x: ap(app(f, x[0]), *x[1:]) if x else f
tx = case(app(bi("unConstrData"), var(1)), lam(lam(app(F("headList"), var(1)))))
E = "0100" "1" "0001" "0"   # a bytestring constant's head; its bytes follow
P2 = {
 "over-applied: [ifThenElse true f g unit]": prog(lam(ap(F("ifThenElse"), true, lam(var(1)), lam(error), unit))),
 "over-applied: [headList l x] on Data": prog(lam(ap(F("headList"), fields, unit))),
 "force after the arguments": prog(lam(force(ap(F("ifThenElse", 0), true, unit, unit)))),
 "chooseList: second force after the list": prog(lam(ap(force(ap(F("chooseList", 1), fields)), unit, unit))),
 "a builtin one force short, unused": prog(lam(app(lam(unit), F("chooseList", 1)))),
 "case (constr 2) picks branch 2": prog(lam(case(constr(2), error, error, unit))),
 "case (constr 1), one branch": prog(lam(case(constr(1), unit))),
 "constr's fields are run first": prog(lam(case(constr(0, error), lam(unit)))),
 "too many fields for the branch": prog(lam(case(constr(0, unit, unit), lam(unit)))),
 "too few fields: a function comes back": prog(lam(case(constr(0, unit), lam(lam(unit))))),
 "case on a number of 2^64": prog(lam(case(num(2 ** 64), unit))),
 "case on a function": prog(lam(case(lam(unit), unit))),
 "case on a partial builtin": prog(lam(case(bi("unIData"), unit))),
 "case on an empty Value": prog(lam(case(con([13], "0"), unit))),
 "case on an empty array": prog(lam(case(con([7, 12, 8], "0"), unit))),
 "case on a constant pair (unit, unit)": prog(lam(case(con([7, 7, 6, 3, 3]), lam(lam(unit))))),
 "case on a constant list of numbers": prog(lam(case(con([7, 5, 0], "1" + nat(0) + "0"), lam(lam(case(var(2), unit)))))),
 "a list of units, one long, as a branch counter": prog(lam(case(con([7, 5, 3], "10"), lam(lam(case(var(1), error, unit)))))),
 "dropList -1 keeps the list": prog(lam(case(ap(F("dropList"), num(-1), fields), lam(lam(unit))))),
 "dropList 0": prog(lam(case(ap(F("dropList"), num(0), fields), lam(lam(unit))))),
 "dropList 3 of 3": prog(lam(case(ap(F("dropList"), num(3), fields), error, unit))),
 "dropList 9 of 3": prog(lam(case(ap(F("dropList"), num(9), fields), error, unit))),
 "equalsData, small on the left": prog(lam(case(ap(bi("equalsData"), app(bi("iData"), num(0)), var(1)), unit))),
 "equalsData, small on the right": prog(lam(case(ap(bi("equalsData"), var(1), app(bi("iData"), num(0))), unit))),
 "equalsData, itself (the whole context)": prog(lam(case(ap(bi("equalsData"), var(1), var(1)), error, unit))),
 "lookupCoin in an empty Value": flatbits(["0010" "1001" "0011" "0011" "0011" + bi("lookupCoin") + E, b"", E, b"", con([13], "0") + "1" + unit + "0"]),
 "unValueData of a map with no ADA (the mint's shape)": prog(lam(app(lam(unit), app(bi("unValueData"), app(bi("mapData"), app(bi("mkNilPairData"), unit)))))),
 "insertCoin 0 into an empty Value": flatbits(["0010" "0011" + lam(unit) + "0011" "0011" "0011" "0011" + bi("insertCoin") + E, b"", E, b"", num(0) + con([13], "0")]),
 "a constant list of two Data, (con (list data) [C0 [], C1 []])": flatbits(["0010" "1001" "0100" "1" "0111" "1" "0101" "1" "1000" "0" "1", bytes.fromhex("d87980"), "1", bytes.fromhex("d87a80"), "0" "1" + lam(lam(unit)) + "0"]),
 "[unListData (data [C0 [], C1 []])]": flatbits(["0010" "1001" "0011" + bi("unListData") + "0100" "1" "1000" "0", bytes.fromhex("82d87980d87a80"), "1" + lam(lam(unit)) + "0"]),
 "lessThanInteger": prog(lam(case(ap(bi("lessThanInteger"), num(3), num(5)), error, unit))),
 "lessThanEqualsInteger": prog(lam(case(ap(bi("lessThanEqualsInteger"), num(3), num(5)), error, unit))),
 "subtractInteger 5 4": prog(lam(case(ap(bi("subtractInteger"), num(5), num(4)), error, unit))),
 "arguments after a failing function aren't reached": prog(lam(app(error, var(1)))),
 "the program is a case that gives a function": prog(case(unit, lam(unit))),
}
if __name__ == "__main__":
    f = H / "probes2.json"; f.write_text(json.dumps([dict(name=n, hex=h) for n, h in P2.items()]))
    r = subprocess.run(["node", "--no-warnings", "--import", "./third_party/Gigsy-round3/scripts/ts-hooks.mjs", str(LAW / "probe.mjs"), str(f)], capture_output=True, text=True, cwd=node.R)
    if r.returncode: sys.exit(r.stderr[-1500:])
    j = json.loads(r.stdout.splitlines()[-1]); base = tuple(map(int, j["over-applied: [ifThenElse true f g unit]"].split()[1:])) if 0 else None
    for n, h in P2.items():
        x = node.run(h, node.TX["owner"][0]); x = f"yes {x[0]} {x[1]}" if isinstance(x, tuple) else "no: " + re.sub(r"\s+", " ", re.sub(r"^.*?(Script evaluation error:|Error:)", "", x, flags=re.S))[:110]
        same = x == j[n] or (x[:2] == "no" and j[n][:3] != "yes"); print(f"{'  ' if same else '!!'} {len(h) // 2:3} {n:62} judge {j[n][:44]:46} node {x}")
