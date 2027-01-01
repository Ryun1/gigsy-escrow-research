#!/usr/bin/env python3
"""meas.py NAME FILE.src|'SOURCE' ..: price, bits, spare bits, steps on the scored transactions (cached in scored.json). Fast: no judge."""
import json, sys, math
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[3]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab")]
import engine, uplc
from engine import uncbor
NAMES = "secret owner time-lock two-of-three shop swap counter escrow".split()
CACHE = H / "scored.json"
if CACHE.exists(): _S = json.loads(CACHE.read_text())
else:
    _S = {n: [r["runs"] for r in json.loads((R / f"lab/c3/work/{n}.json").read_text())["rows"] if r["scored"]] for n in NAMES}
    CACHE.write_text(json.dumps(_S))
_C = {}
def ctxs(n):
    if n not in _C: _C[n] = [[uncbor(bytes.fromhex(c)) for c in runs] for runs in _S[n]]
    return _C[n]
class P:
    def __init__(s, src):
        s.term = uplc.parse(src); s.bits = uplc.bits(s.term); s.size = uplc.size(s.term); s.f = engine.comp(s.term)
        n = s.size - (1 if s.size < 25 else 2 if s.size < 258 else 3); s.spare = 8 * n - s.bits
def score(n, src): return engine.score(P(src), ctxs(n))
def best(n): return min((R / f"candidates/c3/{n}").glob("best-*.src"), key=lambda p: int(p.stem.split("-")[1]))
if __name__ == "__main__":
    n = sys.argv[1]
    for a in sys.argv[2:] or [str(best(n))]:
        s = score(n, Path(a).read_text() if a.endswith(".src") else a)
        print(a[-60:], s or "REFUSES a scored transaction")
