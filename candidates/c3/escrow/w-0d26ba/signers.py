"""signers.py FILE..: many refunds in one transaction, with many cosigners sorted before the poster. Method and size limits from candidates/c3/w-0d26ba-orch/batch.py, for the escrow's refund.
Smallest transaction: L locks, N signers, no output (all to the fee), a start time, the script held by one of the locks, redeemer Constr 1 [].
Different posters are allowed: the places of the posters add up to S, anything up to L x (N-1). Costs grow with S, so the largest S theirs can pay for is what counts."""
import json, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab")]
import engine
from engine import D, uncbor, MEM
d = json.loads((R / "lab/c3/work/escrow.json").read_text()); ref = Path(tempfile.mkdtemp()) / "theirs.hex"; ref.write_text(d["ours"])
rows = [uncbor(bytes.fromhex(c)) for r in d["rows"] if r["scored"] for c in r["runs"]]; c = next(x for x in rows if x.v[1][1].v[0] == 1); assert c.v[1][1].v[1] == []
M, U = 16_500_000, 10_000_000_000
def ctx(n, inputs=0):
    tx, red, info = c.v[1]; g = list(tx.v[1]); g[8] = D("L", [D("B", i.to_bytes(28, "big")) for i in range(n)] + g[8].v); g[0] = D("L", g[0].v + [g[0].v[-1]] * inputs)
    return D("C", (0, [D("C", (0, g)), red, info]))
def cost(p, n, inputs=0):
    r = engine.run(p.f, ctx(n, inputs)); assert r is not None; return divmod(r, MEM)
def line(p):
    a, b, e = cost(p, 0), cost(p, 1), cost(p, 120); s = (b[0] - a[0], b[1] - a[1]); assert e == (a[0] + 120 * s[0], a[1] + 120 * s[1]) and cost(p, 0, 300) == a; return a, s
h = lambda n: 1 if n < 24 else 2 if n < 256 else 3
def size(L, N, mem):
    body = 1 + (1 + h(L) + 36 * L) + (1 + 1) + (1 + 5) + (1 + 5) + (1 + 1 + 36) + (1 + h(N) + 30 * N) + (1 + 34)
    wits = 1 + (1 + h(N) + 101 * N) + (1 + h(L) + sum(1 + 1 + (1 if i < 24 else 2 if i < 256 else 3) + 3 + 1 + (3 if mem < 65536 else 5) + 5 for i in range(L)))
    return 1 + body + wits + 2
ta, ts = line(engine.Program(ref)); lov = lambda s: s[0] * .0577 + s[1] * .0000721
print("theirs: refund", ta, "each extra signer", ts, f"({lov(ts):.0f} lovelace)")
fits = sum(1 for L in range(1, 340) for n in range(124) if size(L, n + 1, ta[0] + n * ts[0]) <= 16384)
full = [(L, n) for L in range(1, 340) for n in range(124) if size(L, n + 1, ta[0] + n * ts[0]) <= 16384 and (L * (ta[0] + n * ts[0]) > M or L * (ta[1] + n * ts[1]) > U)]
print(f"{fits} shapes fit 16,384 bytes; theirs can't pay for every poster last in {len(full)}")
for f in sys.argv[1:]:
    p = engine.Program(f); a, s = line(p); bad = []; worst = [0, 0]; last = []
    for L in range(1, 340):
        for n in range(124):
            z = size(L, n + 1, ta[0] + n * ts[0])
            if z > 16384: break
            S = min(L * n, (M - L * ta[0]) // ts[0], (U - L * ta[1]) // ts[1])
            if S < 0: break
            o = [L * a[i] + S * s[i] for i in (0, 1)]; worst = [max(worst[0], o[0] / M), max(worst[1], o[1] / U)]
            if o[0] > M or o[1] > U:
                bad.append((L, n, S, z, *o))
                if S == L * n: last.append((L, n, z, *o))
    over = [next((n for n in range(124) if a[i] + n * s[i] > ta[i] + n * ts[i]), None) for i in (0, 1)]
    print(f"{p.name}: refund {a}, each extra signer {s} ({lov(s):.0f} lovelace) | {len(bad)} batches fit theirs and not ours" + (f", smallest {min(bad, key=lambda b: b[3])}; with one poster, last of all: {len(last)}" + (f", smallest {min(last, key=lambda b: b[2])}" if last else "") if bad else "") + f" | ours needs at most {worst[0]:.1%} of mem, {worst[1]:.1%} of cpu | dearer than theirs for one lock from (mem, cpu) {over} others")
