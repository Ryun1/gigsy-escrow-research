"""why.py: which honest transactions drop-opener refuses, and what dl-third lets out when the datum has another shape"""
import json, tempfile
from pathlib import Path
from priceall import R, engine
from engine import D, uncbor
d = json.loads((R / "lab/c3/work/escrow.json").read_text())
ref = Path(tempfile.mkdtemp()) / "r.hex"; ref.write_text(d["ours"]); ref = engine.Program(ref)
ok = lambda p, c: engine.run(p.f, c) is not None
p = engine.Program("drop-opener.src"); n = 0
for r in d["rows"]:
    if r["want"]:
        for c in map(lambda x: uncbor(bytes.fromhex(x)), r["runs"]):
            if ok(ref, c) and not ok(p, c):
                n += 1; tx, red, info = c.v[1]; f = tx.v[1]; own = info.v[1][0]
                print("refused:", str(red)[:80], "| range", str(f[7])[:100], "| inputs", len(f[0].v), "| our datum", str(info.v[1][1])[:120])
print(n, "honest runs refused by drop-opener")
p = engine.Program("dl-third.src"); best = engine.Program("../best-10301.src")
for name, c in zip(("award", "refund"), [uncbor(bytes.fromhex(c)) for r in d["rows"] if r["scored"] for c in r["runs"]]):
    tx, red, info = c.v[1]; dat = info.v[1][1].v[1][0]
    for w, new in (("two fields", dat.v[1]), ("one field", dat.v[1][:1]), ("three fields", dat.v[1] + [D("I", 7)])):
        for extra in (0, 1):
            rd = D("C", (red.v[0], red.v[1] + [D("I", 9)] * extra))
            x = D("C", (0, [tx, rd, D("C", (info.v[0], [info.v[1][0], D("C", (0, [D("C", (0, new))]))]))]))
            print(name, "|", w, "| extra redeemer field" if extra else "|", "| theirs", ok(ref, x), "dl-third", ok(p, x), "best", ok(best, x))
