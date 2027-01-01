"""odd.py FILE..: ledger-possible oddities for the time lock, against the organiser's contract: huge and negative times, no start, an end only, many signers, no datum, any redeemer."""
import sys, json, tempfile, random
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "lab/r2"), str(R / "lab")]
import engine
from engine import D, uncbor
C = lambda t, *f: D("C", (t, list(f))); I = lambda n: D("I", n); B = lambda b: D("B", b); L = lambda x: D("L", list(x))
d = json.loads((R / "lab/c3/work/time-lock.json").read_text())
base = uncbor(bytes.fromhex(next(r for r in d["rows"] if r["scored"])["runs"][0]))
tx, red, info = base.v[1]; f = tx.v[1]; own = info.v[1][0]
ks = [B(bytes([i]) * 28) for i in range(1, 200)]; N = C(1)
def ctx(owner, opens, start, end, sig, rd=I(0), datum=True, closed=C(1)):
    g = list(f); lo = C(0, C(0) if start is None else C(1, I(start)), closed); hi = C(0, C(2) if end is None else C(1, I(end)), C(1) if end is None else C(0))
    g[7] = C(0, lo, hi); g[8] = L(sig); dt = C(0, owner, I(opens)); return C(0, C(0, *g), rd, C(1, own, C(0, dt) if datum else N))
cs = []; ts = [0, 1, -1, 5, -5, 2**63, 2**64, -2**64, 2**64 + 1, 10**40, -10**40, 1800000000000, 1800000000001, 1799999999999]
for o in ts:
    for s in [*ts, None]:
        for e in (None, (s or 0) + 1):
            for sig in ([], [ks[0]], [ks[1]], ks[:3], ks[1:5]): cs.append((f"opens {o} start {s} end {e} signers {len(sig)}", ctx(ks[0], o, s, e, sig)))
for rd in (N, L([]), B(b""), D("M", []), C(0, ks[0]), info, tx, C(7, *f)): cs += [("redeemer", ctx(ks[0], 5, s, None, [ks[i]], rd)) for s in (4, 5, None) for i in (0, 1)]
cs += [("no datum", ctx(ks[0], 0, 5, None, ks[:n], datum=False)) for n in range(4)]
for n in (130, 198): cs += [(f"{n} signers, owner at {i}", ctx(ks[i], 0, 5, None, ks[:n])) for i in (0, 1, n // 2, n - 1, n)]
ref = R / "candidates/c3/time-lock/ours.hex"
def go(p, c):
    try: r = engine.run(p.f, c)
    except engine.Over: return "over", None
    return r is not None, r
P = [engine.Program(str(x)) for x in [ref, *sys.argv[1:]]]; want = [go(P[0], c) for _, c in cs]
print("cases", len(cs), "opened by theirs", sum(w[0] is True for w in want))
for p in P[1:]:
    got = [go(p, c) for _, c in cs]; bad = [cs[i][0] for i in range(len(cs)) if got[i][0] != want[i][0]]
    dear = [cs[i][0] for i in range(len(cs)) if got[i][1] and want[i][1] and any(a > b for a, b in zip(engine.units(got[i][1]), engine.units(want[i][1])))]
    print(p.name, "different answers:", len(bad), bad[:3], "| uses more than theirs:", len(dear), dear[:3])
    for n, g, w in zip([x[0] for x in cs], got, want):
        if n.startswith("198 signers, owner at 197"): print("  ", n, "ours", engine.units(g[1]), "theirs", engine.units(w[1]))
