"""long.py: mem and cpu of the organiser's contract and ours when an ordinary transaction gets 150 more outputs and 300 more signers, put first."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab")]
import engine
from engine import uncbor, D
F = R / "candidates/c3/x-f4d10f/facts"
for n, f in dict(counter="counter9a", shop="shop5", swap="swap8").items() | {("two-of-three", "two2")}:
    d = json.loads((R / f"lab/c3/work/{n}.json").read_text()); c = uncbor(bytes.fromhex(next(r for r in d["rows"] if r["scored"])["runs"][0]))
    tx, red, info = c.v[1]; g = list(tx.v[1]); o = g[2].v[-1]
    far = D("C", (0, [D("C", (0, [D("C", (0, [D("B", b"\7" * 28)])), D("C", (1, []))])), *o.v[1][1:]]))
    g[2] = D("L", [far] * 150 + list(g[2].v)); g[8] = D("L", [D("B", i.to_bytes(28, "big")) for i in range(300)] + list(g[8].v))
    x = D("C", (0, [D("C", (0, g)), red, info]))
    for who, p in (("organiser", R / f"lab/c3/work/{n}.ref.hex"), (f, F / f"{f}.hex")):
        r = engine.run(engine.Program(str(p)).f, x); print(n, who, "refused" if r is None else engine.units(r))
