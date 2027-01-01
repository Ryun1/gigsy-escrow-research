"""Ours against the reference on hand-made contexts: every purpose, odd redeemers, odd datums. Usage: attack.py FILE.hex .."""
import sys, json, hashlib, random, itertools, tempfile
from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0] = [str(R/"lab/r2"), str(R/"lab"), str(R/"lab/c3")]
import engine; from engine import D, uncbor
C = lambda t, *f: D("C", (t, list(f))); I = lambda n: D("I", n); B = lambda b: D("B", b); L = lambda *x: D("L", list(x)); M = lambda *x: D("M", list(x))
d = json.loads((R/"lab/c3/work/secret.json").read_text())
tx = uncbor(bytes.fromhex(next(r for r in d["rows"] if r["scored"])["runs"][0])).v[1][0]
ref = Path(tempfile.mkdtemp())/"ref.hex"; ref.write_text(d["ours"]); P = [engine.Program(str(f)) for f in [ref, *sys.argv[1:]]]
sha = lambda b: hashlib.sha256(b).digest(); own = C(0, B(b"\7"*32), I(0)); none = C(1); some = lambda x: C(0, x)
def opens(p, c):
    try: return engine.run(p.f, c) is not None
    except engine.Over: return "over"
word = b"open sesame"; h = sha(word); good = B(word); cred = C(1, B(bytes(28))); addr = C(0, cred, none)
words = [bytes(n) for n in (0, 1, 31, 32, 63, 64, 65, 128, 1000, 16000)]
reds = [good, I(0), I(1), I(-1), I(2**600), C(0), C(0, good), C(1, good), L(), L(good), M(), M((good, good)), B(h), B(b""), B(word+b"\0"), some(B(h))]
cases = []
for w in words: cases += [("spend, right word", C(1, own, some(B(sha(w)))), B(w)), ("spend, wrong word", C(1, own, some(B(sha(w)))), B(w+b"x"))]
for r in reds: cases.append(("spend, odd redeemer", C(1, own, some(B(h))), r))
for dt in (B(b""), B(h[:31]), B(h+b"\0"), B(h[:-1]+bytes([h[-1]^1])), B(bytes(32)), B(b"\xff"*32)): cases.append(("spend, near hash", C(1, own, some(dt)), good))
cases.append(("spend, no datum", C(1, own, none), good))
for dt in (I(0), C(0, B(h)), C(0), L(B(h)), M()): cases.append(("spend, datum of another shape", C(1, own, some(dt)), good))
certs = [C(t, cred, *x) for t in range(11) for x in ([], [none], [some(B(h))], [some(I(5))], [C(0, B(h))], [I(5)], [C(0, B(h)), I(5)], [B(h), B(h)])] + [C(7, B(h), B(h)), C(8, B(h), I(500))]
props = [C(0, I(10**11), addr, a) for a in (C(6), C(2, M((cred, I(5))), some(B(h))), C(5, none, C(0, C(0, B(h)), some(B(h)))))]
other = [("mint", C(0, B(bytes(28))))] + [("mint", C(0, B(h[:28])))] + [("withdraw", C(2, c)) for c in (cred, C(0, B(h[:28])))] + [("certificate", C(3, I(i), c)) for i in (0, 1, 5) for c in certs]
other += [("vote", C(4, C(t, c))) for t in (0, 1) for c in (cred, C(0, B(h[:28])))] + [("vote", C(4, C(2, B(h[:28]))))] + [("proposal", C(5, I(i), p)) for i in (0, 1) for p in props]
for n, i in other: cases += [(n, i, r) for r in reds]
# shapes the ledger never makes: how far the agreement goes
rnd = random.Random(1); leaf = lambda: rnd.choice([B(h), some(B(h)), own, none, I(1), cred])
wild = [("impossible shape", C(rnd.randrange(8), *[leaf() for _ in range(rnd.randrange(5))]), good) for _ in range(3000)]
for p in P:
    tot, op, diff = {}, {}, {}
    for n, i, r in cases + wild:
        c = C(0, tx, r, i); a, b = opens(P[0], c), opens(p, c); tot[n] = tot.get(n, 0)+1; op[n] = op.get(n, 0)+(b is True)
        if a != b: diff.setdefault(n, []).append((a, b, i.key.hex() if isinstance(i.key, bytes) else str(i.key)[:90]))
    print(p.name); [print(f"  {n}: {tot[n]} cases, {op[n]} open, {len(diff.get(n, []))} differ from the reference") for n in tot]
    for n, x in diff.items(): print("   ", n, x[:3])
