#!/usr/bin/env python3
"""cases.py cases DUMP.json OUT.txt   the judge's transactions (from judge.mjs dump) for the fast search in lab/c3/refill; scored ones first
cases.py tok FILE.src..             FILE.tok beside each, for the same program
cases.py check DUMP.json OUT.txt FILE.src..   the fast search's machine against our engine: every answer, and the price"""
import json, random, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "r2"), str(H.parent)]
import engine, uplc, c3
from engine import uncbor
class Wide(Exception): pass
def ref_file(d): f = H / "work" / f"{d['id']}.ref.hex"; f.write_text(d["ours"]); return str(f)
def extra(rows):
    o = [c for _, c in c3.others([r for r in rows if r["scored"] or r["want"]][:12])]; random.Random(7).shuffle(o); return o[:4000]
def cases(dump, out):
    d = json.loads(Path(dump).read_text()); T = {}; O = []; G = []; wide = 0
    def it(d):
        k, v = d.k, d.v
        if k == "I":
            if not -(1 << 63) <= v < 1 << 63: raise Wide
            key = (k, v)
        elif k == "B": key = (k, v)
        elif k == "C": key = (k, v[0], *[it(x) for x in v[1]])
        elif k == "L": key = (k, *[it(x) for x in v])
        else: key = (k, *[y for a, b in v for y in (it(a), it(b))])
        i = T.get(key)
        if i is None: i = T[key] = len(O); O.append(key)
        return i
    rows = sorted(d["rows"], key=lambda r: not r["scored"]); n = sum(r["scored"] for r in rows)
    for r in rows:
        if not r["runs"]: continue
        try: G.append((int(r["want"]), [it(uncbor(bytes.fromhex(c))) for c in r["runs"]]))
        except Wide: wide += 1; assert not r["scored"]
    # uses the judge never tries (certificates, votes, proposals, hostile mints and withdrawals): the reference refuses them all, and so must ours
    p = engine.Program(ref_file(d)); m = 0
    for c in extra(rows):
        if engine.run(p.f, c) is not None: raise SystemExit("the reference opens for a use other than spending")
        G.append((0, [it(c)])); m += 1
    print(m, "other uses added, all refused by the reference")
    with open(out, "w") as f:
        f.write(f"{len(O)} {len(G)} {n}\n")
        for k in O: f.write(f"B {k[1].hex()}\n" if k[0] == "B" else " ".join(map(str, k)) + "\n")
        for w, g in G: f.write(" ".join(map(str, [w, *g])) + "\n")
    print(f"{len(G)} transactions, {sum(w for w, _ in G)} allowed, {n} scored, {wide} left out (whole numbers past 64 bits)")
def tok(t):
    r = []
    def go(t, d):
        k = t[0]
        if k == "var": r.extend(("v", str(d - 1 - t[1])))
        elif k == "lam": r.append("l"); go(t[1], d + 1)
        elif k == "app": r.append("a"); go(t[1], d); go(t[2], d)
        elif k == "force":
            n = 0; u = t
            while u[0] == "force": n += 1; u = u[1]
            if u[0] != "builtin" or n != engine.FORCES.get(u[1], 0): raise SystemExit("the fast search has no force or delay")
            r.extend(("b", u[1]))
        elif k == "builtin": r.extend(("b", t[1]))
        elif k == "error": r.append("e")
        elif k == "case":
            r.extend(("c", str(len(t[2])))); go(t[1], d)
            for b in t[2]: go(b, d)
        elif k == "constr":
            r.extend(("s", str(t[1]), str(len(t[2]))))
            for b in t[2]: go(b, d)
        elif k == "con":
            y, v = t[1], t[2]
            if y == "int": r.extend(("ki", str(v)))
            elif y == "unit": r.append("ku")
            elif y == "bool": r.append("kt" if v else "kf")
            elif y == "nil" or y == ("list", "data") and not v: r.append("kn")
            elif y == "bytes": r.extend(("ky", "x" + v.hex()))
            elif y == "data": r.extend(("kd", v if isinstance(v, str) else v.hex()))
            else: raise SystemExit(f"the fast search has no {y} constant")
        else: raise SystemExit(f"the fast search has no {k}")
    go(t, 0); return " ".join(r)
def main(a):
    if not a: sys.exit(__doc__)
    if a[0] == "cases": cases(a[1], a[2])
    elif a[0] == "tok":
        for f in a[1:]: Path(f).with_suffix(".tok").write_text(tok(uplc.parse(Path(f).read_text())) + "\n")
    elif a[0] == "check":
        d = json.loads(Path(a[1]).read_text()); rows = [r for r in d["rows"] if r["runs"]]; score = [[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in rows if r["scored"]]; bad = 0; OT = extra(sorted(rows, key=lambda r: not r['scored']))
        for f in a[3:]:
            Path(f).with_suffix(".tok").write_text(tok(uplc.parse(Path(f).read_text())) + "\n"); subprocess.run([sys.executable, H.parent / 'r2/tohex.py', f], check=True); p = engine.Program(str(Path(f).with_suffix(".hex"))); s = engine.score(p, score)
            o = subprocess.run([H / "refill/target/release/refill", a[2], Path(f).with_suffix(".tok"), "--check"], capture_output=True, text=True); assert o.returncode == 0, o.stderr
            wrong = sum(engine.run(p.f, c) is not None for c in OT)
            for r in rows:
                try: ok = all(engine.run(p.f, uncbor(bytes.fromhex(c))) is not None for c in r["runs"])
                except engine.Over: ok = False
                wrong += ok != r["want"]
            line = o.stdout.strip(); w = int(line.split("|")[1].split()[0]); pr = float(line.split("approx ")[1].split()[0]); good = w == wrong and s and abs(pr - s["award"]) < 2; bad |= not good
            print(f"{'same' if good else 'DIFFERENT'}: {Path(f).name}: engine {s and s['award']}, {wrong} wrong; search {pr}, {w} wrong")
        return bad
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
