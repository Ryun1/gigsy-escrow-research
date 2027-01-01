"""the transactions the fast checker counts as refused by drop-opener, looked up in the case file itself"""
import json, tempfile
from pathlib import Path
from priceall import R, engine
from engine import uncbor
d = json.loads((R / "lab/c3/work/escrow.json").read_text()); ref = Path(tempfile.mkdtemp()) / "r.hex"; ref.write_text(d["ours"])
ps = [engine.Program(x) for x in (ref, "drop-opener.src", "../best-10301.src")]
print("rows", len(d["rows"]), "allowed", sum(r["want"] for r in d["rows"]))
for i, r in enumerate(d["rows"]):
    cs = [uncbor(bytes.fromhex(c)) for c in r["runs"]]; a = [p.answer(cs) for p in ps]
    if (a[1] == 1) != bool(r["want"]) or (a[0] == 1) != bool(r["want"]): print(i, "want", r["want"], "theirs, drop-opener, best:", a, "runs", len(cs), "| red", [str(c.v[1][1])[:60] for c in cs][:3])
f = open(R / "lab/c3/work/escrow.cases"); n, g, s = map(int, f.readline().split()); print("case file:", g, "transactions; dump rows:", len(d["rows"]))
