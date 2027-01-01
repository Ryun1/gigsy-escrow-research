"""Prices every Round 2 .src/.hex on Challenge 3's two scored transactions, in one process. Prints award and refund steps apart."""
import json, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "lab/c3"), str(R / "lab/r2"), str(R / "lab")]
import engine
from engine import uncbor
d = json.loads((R / "lab/c3/work/escrow.json").read_text()); score = [[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in d["rows"] if r["scored"]]
def one(f):
    p = engine.Program(f); s = engine.score(p, score)
    if not s: return None
    cost = []
    for g in score:
        t = 0
        for c in g:
            engine.C_[0] = 0; engine.run(p.f, c); t += engine.C_[0]
        mem, cpu = t >> 60, t & ((1 << 60) - 1); cost.append(mem * .0577 + cpu * .0000721)
    return s["award"], s["bytes"], s["bits"], s["spare"], round(cost[0]), round(cost[1]), s["steps"]
if __name__ == "__main__":
    fs = sys.argv[1:] or [str(p) for e in ("src", "hex") for p in sorted((R / "candidates").rglob("*." + e)) if "/c3/" not in str(p)]
    seen = {}; bad = 0; out = []
    for f in fs:
        try:
            p = engine.Program(f); k = repr(p.term)
            if k in seen: seen[k].append(f); continue
            seen[k] = [f]; r = one(f)
            if r: out.append((r, k))
            else: bad += 1
        except (Exception, RecursionError) as e: bad += 1
    print(f"; {len(fs)} files, {len(seen)} different programs, {bad} unreadable or refusing a scored transaction. price bytes bits spare award-run refund-run steps files")
    for r, k in sorted(out, key=lambda x: x[0]): print(*r, " ".join(x.replace(str(R) + "/candidates/", "") for x in seen[k][:4]), f"(+{len(seen[k])-4})" if len(seen[k]) > 4 else "")
