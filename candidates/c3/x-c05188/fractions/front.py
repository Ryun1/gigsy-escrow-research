"""front.py NAME   every .src and .tok-less program already in candidates/c3 that opens both scored transactions: least run for each number of bits"""
import sys, time
from price import *
name = sys.argv[1]; C = scored(name); T = time.time(); best = {}; n = m = 0; seen = set()
bad = [c for r in json.load(open(R / f"lab/c3/work/{name}.json"))["rows"] if not r["want"] and len(r["runs"]) == 1 for c in r["runs"]]
bad = [engine.uncbor(bytes.fromhex(c)) for c in bad[:: max(1, len(bad) // 60)]]
good = [r["runs"] for r in json.load(open(R / f"lab/c3/work/{name}.json"))["rows"] if r["want"] and len(r["runs"]) == 1]
good = [engine.uncbor(bytes.fromhex(r[0])) for r in good[:: max(1, len(good) // 60)]]
engine.LIMIT[0] = min(engine.LIMIT[0], engine.LIMIT[0])
def ok(f, c):
    try: return engine.run(f, c) is not None
    except Exception: return False
for f in sorted((R / "candidates/c3").rglob("*.src")):
    if "UNSAFE" in f.name or "fractions" in str(f) or f.stat().st_size > 4000: continue
    s = f.read_text(errors="ignore"); n += 1
    if s in seen: continue
    seen.add(s)
    try: p = price(s, C)
    except Exception: continue
    if not p: continue
    g = engine.comp(uplc.parse(s))
    if any(ok(g, c) for c in bad) or not all(ok(g, c) for c in good): continue
    m += 1
    if p[0] not in best or p[1] < best[p[0]][0]: best[p[0]] = (p[1], p[2], f.relative_to(R / "candidates/c3"))
print(f"{name}: {n} files, {m} right on a sample of 120, {time.time() - T:.1f} s")
low = 1e9
for b in sorted(best):
    if best[b][0] < low: low = best[b][0]; print(f"  {b} bits, run {best[b][0]:.3f}, {best[b][1]:.3f}  {best[b][2]}")
