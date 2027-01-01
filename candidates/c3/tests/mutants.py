#!/usr/bin/env python3
"""mutants.py NAME..: programs that are wrong in one place, made from our best: a test (a case on true or false) that always goes one way, a compared value that's skipped, a number off by one.
Writes tests/wrong/NAME.tok (one a line) and NAME.txt, and says which ones the test set misses. A miss is either a hole in the tests or a change that makes no difference: look at each."""
import copy, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(R / "lab/c3"), str(R / "lab/r2"), str(R / "lab")]
import build, cases, uplc
def nodes(x, p=()):
    yield p, x
    if isinstance(x, list):
        for i, y in enumerate(x): yield from nodes(y, p + (i,))
def swap(x, p, v):
    x = copy.deepcopy(x)
    if not p: return v
    build.get(x, p[:-1])[p[-1]] = v; return x
CMP = ("#equalsData", "#lessThanEqualsInteger", "#lessThanInteger", "#equalsInteger", "#equalsByteString")
for name in sys.argv[1:]:
    f = min((R / f"candidates/c3/{name}").glob("best-*.src"), key=lambda f: int(f.stem.split("-")[1])); x = uplc.read(uplc.tokens(f.read_text())); out = {}
    def add(what, y):
        t = build.text(y)
        try: out.setdefault(cases.tok(uplc.parse(t)), (what, t))
        except Exception: pass
    for p, y in nodes(x):
        if not isinstance(y, list) or not y: continue
        h = y[0]; s = build.text(y)[:90]
        if h == "APP" and y[1] in CMP:
            for b in ("true", "false"): add(f"{b} for {s}", swap(x, p, b))
            if len(y) == 4:
                add(f"other way round {s}", swap(x, p, ["APP", y[1], y[3], y[2]]))
                if y[1] in CMP[1:4]: add(f"swapped < and <= {s}", swap(x, p, ["APP", {"#lessThanEqualsInteger": "#lessThanInteger", "#lessThanInteger": "#lessThanEqualsInteger"}.get(y[1], y[1]), y[2], y[3]]))
        if h == "case" and len(y) == 4:
            for i in (2, 3): add(f"always branch {i - 1} of {s}", swap(x, p, y[i]))
        if h == "case" and len(y) == 3: add(f"empty list lets it through at {s}", swap(x, p, [*y, "unit"]))
        if h == "APP" and y[1] == "#dropList" and len(y) > 2 and y[2].isdigit():
            for d in (-1, 1): add(f"field {int(y[2]) + d} for {s}", swap(x, p, ["APP", "#dropList", str(int(y[2]) + d), *y[3:]]))
        for i, z in enumerate(y):
            if z == "error": add(f"unit for error in {s}", swap(x, p + (i,), "unit"))
            if z == "unit": pass
    D = R / "candidates/c3/tests/wrong"; (D / f"{name}.tok").write_text("\n".join(out) + "\n"); v = list(out.values()); (D / f"{name}.txt").write_text("\n".join(f"{i}\t{a}\t{b}" for i, (a, b) in enumerate(v)) + "\n")
    r = subprocess.run(["nice", R / "lab/c3/refill/target/release/refill", R / f"lab/c3/work/{name}.cases", D / f"{name}.tok", "--rank"], capture_output=True, text=True); assert r.returncode == 0, r.stderr[-300:]
    ok = [int(l.split()[0]) for l in r.stdout.splitlines() if l.split()[3] == "ok"]; print(f"{name}: {len(v)} changed programs, {len(v) - len(ok)} caught, {len(ok)} not")
    for i in ok: print("   ", v[i][0][:150])
