"""slopes.py FILE..: what one more signer, input or output in front costs an award, ours against theirs (mem, cpu). An award runs alone, so if ours is cheaper everywhere no award can fit theirs and not ours."""
import sys, tempfile
from signers import R, engine, rows, D, MEM, d, Path
c = next(x for x in rows if x.v[1][1].v[0] == 0)
ref = Path(tempfile.mkdtemp()) / "theirs.hex"; ref.write_text(d["ours"])
def ctx(k, n):
    tx, red, info = c.v[1]; g = list(tx.v[1]); L = g[k].v
    o = L[-1]
    if k == 0: ref_, out = o.v[1]; new = [D("C", (0, [D("C", (0, [D("B", bytes(32)), D("I", i)])), out])) for i in range(n)]
    elif k == 2: new = [D("C", (0, [L[0].v[1][0], D("M", [(D("B", b""), D("M", [(D("B", b""), D("I", 5 + i))]))]), *L[0].v[1][2:]])) for i in range(n)]
    else: new = [D("B", i.to_bytes(28, "big")) for i in range(n)]
    g[k] = D("L", new + L); return D("C", (0, [D("C", (0, g)), red, info]))
def cost(p, k, n): r = engine.run(p.f, ctx(k, n)); assert r is not None; return divmod(r, MEM)
for f in [ref, *sys.argv[1:]]:
    p = engine.Program(f); a = cost(p, 0, 0); print(p.name, "award", a, {w: tuple((y - x) / 50 for x, y in zip(a, cost(p, k, 50))) for w, k in (("signer", 8), ("input", 0), ("output", 2))})
