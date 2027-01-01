"""pr.py CONTRACT FILE.src|.hex..: unrounded price, bytes, bits, bits over the byte below / under the byte above, run cost of each scored transaction"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "lab/c3"), str(R / "lab/r2"), str(R / "lab")]
import engine
from engine import uncbor
d = json.loads((R / f"lab/c3/work/{sys.argv[1]}.json").read_text()); score = [[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in d["rows"] if r["scored"]]
for f in sys.argv[2:]:
    try: p = engine.Program(f); s = engine.score(p, score)
    except Exception as e: print("BAD", f, repr(e)[:150]); continue
    if not s: print("REFUSES a scored one:", f); continue
    cost = []; st = []
    for g in score:
        t = 0
        for c in g: engine.C_[0] = 0; engine.run(p.f, c); t += engine.C_[0]
        m, u = t >> 60, t & ((1 << 60) - 1); cost.append(m * .0577 + u * .0000721)
    x = sum(cost) / len(cost)
    print(f"{44*s['bytes']+x:9.2f}  {s['bytes']} B {s['bits']} bits (spare {s['spare']}, needs {9-s['spare']} fewer for a byte)  run {x:7.2f} = {', '.join('%.1f'%c for c in cost)}  steps {s['steps']}  {Path(f).name}")
