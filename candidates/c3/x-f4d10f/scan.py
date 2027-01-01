"""scan.py [--top N] [--new MINUTES]: prices every .src of session f4d10f on each contract's scored transactions (a pass there isn't exactness), cheapest first. UNSAFE files are left out."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(R/"lab/r2"), str(R/"lab"), str(R/"lab/c3")]
import engine
from engine import uncbor
N = "secret owner time-lock two-of-three shop swap counter escrow".split(); top = int(sys.argv[2]) if len(sys.argv) > 2 else 5
import time; new = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
S = {}
for n in N:
    d = json.loads((R/f"lab/c3/work/{n}.json").read_text()); S[n] = [[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in d["rows"] if r["scored"]]
out = {n: [] for n in N}
for f in (R/"candidates/c3/x-f4d10f").rglob("*.src"):
    if "UNSAFE" in f.name or time.time() - f.stat().st_mtime > new * 60: continue
    try: p = engine.Program(str(f))
    except Exception: continue
    for n in N:
        try: s = engine.score(p, S[n])
        except Exception: s = None
        if s: out[n].append((s["award"], s["bits"], str(f.relative_to(R/"candidates/c3/x-f4d10f"))))
for n in N:
    print(n)
    for x in sorted(out[n])[:top]: print("  ", *x)
