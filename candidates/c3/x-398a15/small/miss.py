"""miss.py: miss.cases, the owner's scored transaction with 0 and with 1 other signer in front (batch.py's own way of building them), for clean/ (moves.sh with the batch budget built in)"""
import sys, json; from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R/'lab/r2'), str(R/'lab')]
from engine import D, uncbor
d = json.loads((R/'lab/c3/work/owner.json').read_text()); c = uncbor(bytes.fromhex(next(r for r in d['rows'] if r['scored'])['runs'][0])); O = []; T = {}; G = []
def it(d):
    k, v = d.k, d.v; key = (k, v) if k == "I" else ("B", v.hex()) if k == "B" else (k, v[0], *[it(x) for x in v[1]]) if k == "C" else (k, *[it(x) for x in v]) if k == "L" else (k, *[y for a, b in v for y in (it(a), it(b))])
    if key not in T: T[key] = len(O); O.append(key)
    return T[key]
for n in (0, 1):
    tx, red, info = c.v[1]; g = list(tx.v[1]); g[8] = D("L", [D("B", i.to_bytes(28, "big")) for i in range(n)] + list(g[8].v)); G.append(it(D("C", (0, [D("C", (0, g)), red, info]))))
Path(__file__).with_name("miss.cases").write_text(f"{len(O)} 2 2\n" + "".join(" ".join(map(str, k)) + "\n" for k in O) + "".join(f"1 {i}\n" for i in G))
