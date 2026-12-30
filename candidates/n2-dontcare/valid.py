"""valid.py: a ledger-validity predicate for V3 contexts (Conway, PV11) and a suite made only of contexts that satisfy it.
valid(runs) -> None, or the name of the first ledger rule the context breaks. dress() fills the fields the shared generators leave empty."""
import sys, random
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(ROOT / "candidates/auto"), str(ROOT / "lab")]
import core, fuzz
from ctx import *
isB = lambda d, n=28: d[0] == "B" and len(d[1]) == n
isC = lambda d, t, n: d[0] == "C" and d[1][0] == t and len(d[1][1]) == n
F = lambda d: d[1][1]
def cred(c): return (isC(c, 0, 1) or isC(c, 1, 1)) and isB(F(c)[0])
def address(a):
    if not (isC(a, 0, 2) and cred(F(a)[0])): return False
    s = F(a)[1]
    if isC(s, 1, 0): return True
    if not isC(s, 0, 1): return False
    s = F(s)[0]; return (isC(s, 0, 1) and cred(F(s)[0])) or isC(s, 1, 3)
def val(v):
    if v[0] != "M" or not v[1]: return False
    (p, m), *rest = v[1]
    if p != B(b"") or m[0] != "M" or len(m[1]) != 1 or m[1][0][0] != B(b"") or m[1][0][1][1] < 850_000: return False   # ADA first, alone, minimum ADA
    ps = [p[1] for p, _ in rest]
    return ps == sorted(set(ps)) and all(len(p) == 28 for p in ps) and all(m[1] and [n[1] for n, _ in m[1]] == sorted({n[1] for n, _ in m[1]}) and all(q[1] > 0 for _, q in m[1]) for _, m in rest)
def output(o): return isC(o, 0, 4) and address(F(o)[0]) and val(F(o)[1]) and o[1][1][2][1][0] in (0, 1, 2)
def valid(runs):
    txs = [F(c)[0] for c in runs]
    if any(t != txs[0] for t in txs): return "runs see different transactions"
    f = F(txs[0]); refs = [F(i)[0] for i in f[0][1]]; ks = [(F(r)[0][1], F(r)[1][1]) for r in refs]
    if not refs: return "no inputs"
    if ks != sorted(set(ks)) or not all(isB(F(r)[0], 32) and 0 <= F(r)[1][1] < 65536 for r in refs): return "inputs unsorted, repeated or malformed"
    if not all(output(F(i)[1]) for i in f[0][1] + f[1][1]): return "malformed input output"
    if not all(output(o) for o in f[2][1]): return "malformed output (or under minimum ADA)"
    if {repr(F(i)[0]) for i in f[1][1]} & {repr(r) for r in refs}: return "reference input is also an input"
    s = [x[1] for x in f[8][1]]
    if s != sorted(set(s)) or not all(len(x) == 28 for x in s): return "signatories unsorted or repeated"
    lo, hi = F(f[7]); a, b = F(lo)[0], F(hi)[0]
    if F(lo)[1] != C(1) or a[1][0] == 2: return "lower bound open or +inf"
    if b[1][0] == 0 or F(hi)[1] != C(1 if b[1][0] == 2 else 0): return "upper bound shape"
    if a[1][0] == 1 and b[1][0] == 1 and F(a)[0][1] >= F(b)[0][1]: return "empty validity range"
    if a[1][0] == 1 and F(a)[0][1] <= 0: return "time before the epoch"
    reds = [(repr(k), v) for k, v in f[9][1]]; byref = {repr(F(i)[0]): F(i)[1] for i in f[0][1]}; rd = dict(reds)
    for i in f[0][1]:
        if F(F(F(i)[1])[0])[0][1][0] == 1 and repr(C(1, F(i)[0])) not in rd: return "script input without a redeemer"
    for c in runs:
        red, p = F(c)[1:]
        if p[1][0] == 1:
            if repr(F(p)[0]) not in byref: return "own input missing"
            o = byref[repr(F(p)[0])]; d = F(o)[2]
            if F(F(o)[0])[0][1][0] != 1: return "own input is not at a script"
            if d[1][0] == 2 and F(p)[1] != C(0, F(d)[0]) or d[1][0] == 0 and F(p)[1] != C(1): return "purpose datum differs from the inline datum"
            if rd.get(repr(C(1, F(p)[0]))) != red: return "redeemer differs from the redeemers map"
        elif not rd: return "purpose without a redeemer entry"
    return None
def dress(runs, R):
    """one redeemer per script input and per other script purpose; other fields as a real ledger fills them; short ranges fixed"""
    runs0 = runs; red_of = {repr(F(F(r)[2])[0]): F(r)[1] for r in runs if F(r)[2][1][0] == 1}; f = list(F(F(runs[0])[0])); reds = []
    f[8] = L(*[B(x) for x in sorted({s[1] for s in f[8][1]})])
    for i in f[0][1]:
        if F(F(F(i)[1])[0])[0][1][0] == 1: reds.append((C(1, F(i)[0]), red_of.get(repr(F(i)[0]), R.choice([C(0), C(1), I(0), AWARD("builder"), F(runs[0])[1]]))))
    used = {repr(F(i)[0]) for i in f[0][1]}
    f[1] = L(*[C(0, ref(R.randint(61, 90)), out(R.choice(["contract", "staked", "other", "builder"]), 100 * ADA, datum())) for _ in range(R.choice([0, 0, 1]))])
    f[3] = I(R.randint(155000, 900000)); mint = R.choice([M(), M((B(b"\xab" * 28), M((B(b"tok"), I(R.choice([5, -5])))))) ])
    f[5] = R.choice([L(), L(), L(C(0, C(1, h28(0x5d)), C(1)))]); f[6] = R.choice([M(), M(), M((C(1, h28(0x5d)), I(3)))])
    for r in runs:
        p = F(r)[2]
        if p[1][0] != 1: reds.append((p, F(r)[1]))
        if p[1][0] == 0: mint = M((F(p)[0], M((B(b"tok"), I(5)))))
        if p[1][0] == 2: f[6] = M((F(p)[0], I(3)))
        if p[1][0] == 3: f[5] = L(F(p)[1])
    f[4] = mint; f[9] = M(*reds)
    return [C(0, ("C", (0, f)), F(r)[1], F(r)[2]) for r in runs]
def special(R):
    """awards to a script whose hash bytes are the poster's key hash; datum winners; fake winners paid with near-miss addresses"""
    own, d = ref(R.choice([5, 30])), datum(); st = R.choice([C(1), C(0, C(0, C(0, h28(0x12)))), C(0, C(0, C(1, h28(0x12))))]); hb = R.choice([1, 1, 2, SCRIPT])
    w = C(0, C(R.choice([1, 1, 0]), h28(hb)), st); pay = C(0, w, value(R.choice([100, 100, 100, 99]) * ADA), C(0), C(1)); o2 = out(R.choice(["builder", "poster", "contract"]), R.choice([3, 100]) * ADA)
    fake = R.choice([w, w, w, d, C(0, own), own, C(1, own, C(0, d)), C(0, C(1, h28(1)), C(1)), addr("poster"), C(0, C(0, h28(2)), C(1))]); extra = R.choice([[], [], [], [I(0)], [w]])
    ins = sorted([(own, out(R.choice(["contract", "staked"]), 100 * ADA, d)), (ref(R.choice([1, 9, 50])), out(R.choice(["poster", "other"]), 77 * ADA))], key=lambda p: p[0][1][1][0][1])
    return [context(ins, R.choice([[pay], [o2, pay], [pay, o2], [o2]]), R.choice([["poster"], ["poster", "builder"], ["poster", "thief"], ["builder"]]), C(R.choice([0, 0, 0, 1]), fake, *extra), own, d, R.choice([None, DEADLINE + 1]))]
def suite(n, seed):
    R = random.Random(seed); S = []; bad = {}
    while len(S) < n:
        x = R.random(); raw = core.targeted(R) if x < .6 else fuzz.gen(R) if x < .85 else special(R); raw = dress(raw, R); w = valid(raw)
        if w: bad[w] = bad.get(w, 0) + 1; continue
        runs = [core.mk(c) for c in raw]; S.append((runs, core.allowed(core.REAL, runs)))
    return S, bad
if __name__ == "__main__":
    import cost
    S, bad = suite(3000, 7); print("suite", len(S), "allowed", sum(w for _, w in S), "rejected as impossible:", bad)
    R = random.Random(11); cnt = {}; tot = 0
    for _ in range(3000):
        raw = core.targeted(R) if R.random() < .75 else fuzz.gen(R); w = valid(raw); tot += 1; cnt[w] = cnt.get(w, 0) + 1
    print("shared generators, undressed:", tot, cnt)
    for p in sys.argv[1:]:
        f = core.comp(core.named(cost.load(p))); print(p, "diffs on valid suite:", sum(core.allowed(f, r) != w for r, w in S))
