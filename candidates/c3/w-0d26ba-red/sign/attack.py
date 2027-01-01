"""attack.py answers   build contexts, compare each program with the organiser's (engine.py, all of them again on scalus), then the mutants.
attack.py budget    cost of every arrangement of signers, and the worst batch.
Contexts are built directly as Data. ok = the ledger allows it (datum of the described shape included); the others only count as notes."""
import sys, json, hashlib, itertools, random, subprocess, tempfile, collections
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[3]; sys.path[:0] = [str(R / 'lab/r2'), str(R / 'lab')]
import engine, tohex
from engine import D, uncbor, cbor, MEM
C3 = R / 'candidates/c3'; rnd = random.Random(7)
SRC = {'owner': 'owner/best-3350.src', 'time-lock': 'time-lock/best-4996.src', 'two-of-three': 'two-of-three/best-5116.src', 'secret': 'secret/w-0d26ba/f2-filled.src'}
C = lambda t, *f: D('C', (t, list(f))); I = lambda n: D('I', n); B = lambda b: D('B', b); L = lambda x: D('L', list(x)); M = lambda x: D('M', list(x))
sha = lambda b: hashlib.sha256(b).digest(); key = lambda s: sha(b'red ' + s.encode())[:28]
NONE = C(1); some = lambda x: C(0, x); NO = C(0)
num = lambda b, d: (int.from_bytes(b, 'big') + d).to_bytes(28, 'big')
T = 1_800_000_000_000
def rng(lo, hi): return C(0, C(0, C(0) if lo is None else C(1, I(lo)), C(1)), C(0, C(2), C(1)) if hi is None else C(0, C(1, I(hi)), C(0)))
def adr(c, st=None): return C(0, c, NONE if st is None else some(C(0, st)))
def ref(n): return C(0, B(sha(b'%d' % n)), I(n))
def out(a, ada, dat): return C(0, a, M([(B(b''), M([(B(b''), I(ada))]))]), dat, NONE)
SELF = key('the script')
def ctx(info, red, signers, range_=None, dat=None, **f):
    """a whole script context, with fields that fit info"""
    me = adr(C(1, B(SELF))); d = NO if dat is None else C(2, dat)
    ins = [C(0, ref(1), out(me, 2_000_000, d)), C(0, ref(2), out(adr(C(0, B(key('w')))), 50_000_000, NO))]
    k, v = info.v; pur = C(k, *v[:1]) if k == 1 else info
    g = [L(ins), L([]), L([out(adr(C(0, B(key('o')))), 40_000_000, NO)]), I(300_000), M([(v[0], M([(B(b'x'), I(1))]))]) if k == 0 else M([]), L([v[1]]) if k == 3 else L([]),
         M([(v[0], I(0))]) if k == 2 else M([]), range_ or rng(None, None), L(map(B, signers)), M([(pur, red)]), M([]), B(sha(b'tx')), M([(v[0], M([(C(0, B(sha(b'g')), I(0)), C(1))]))]) if k == 4 else M([]), L([v[1]]) if k == 5 else L([]), NONE, NONE]
    for i, x in f.items(): g[int(i[1:])] = x
    return C(0, D('C', (0, g)), red, info)
spend = lambda d: C(1, ref(1), NONE if d is None else some(d))
def reds(d, signers):
    s = [B(x) for x in signers]; sp = spend(d)
    return [I(0), I(-1), I(10**30), B(b''), B(b'\1' * 28), L([]), L(s), M([]), M([(x, x) for x in s]), C(0), C(1), C(0, d), some(some(d)), d, sp, C(1, *s), C(200, d), L([d, d]), C(0, C(0), I(1)), rng(0, None), C(7, I(1), I(2), I(3))]
def certs(c, looks):
    """the 11 kinds of TxCert; c = the script's own credential, looks = values to hide in the rest"""
    k = looks[0] if looks[0].k == 'B' else B(key('k')); dg = C(0, C(0, k)) ; cred = C(0, k)
    r = []
    for o in (NONE, some(I(2_000_000))): r += [C(0, c, o), C(1, c, o)]
    for dl in (C(0, k), C(1, C(0, cred)), C(1, C(1)), C(1, C(2)), C(2, k, C(0, cred)), C(2, k, C(1))): r += [C(2, c, dl), C(3, c, dl, I(2_000_000))]
    return r + [C(4, c, I(500)), C(5, c), C(6, c, I(500)), C(7, c, cred), C(7, c, C(1, k)), C(8, c)], [C(9, k, B(sha(b'v'))), C(10, k, I(5))]
def others(d, signers):
    """(ledger possible, info) for everything that isn't a spend, made to look like the datum or a signer"""
    hs = [SELF] + list(signers[:4]) + ([d.v] if d.k == 'B' else []) + ([x.v for x in d.v if x.k == 'B'] if d.k == 'L' else []) + ([x.v for x in d.v[1] if x.k == 'B'] if d.k == 'C' else []); r = []
    for h in dict.fromkeys(hs):
        h = B(h); c = C(1, h); pk = C(0, h)
        r += [(1, C(0, h)), (1, C(2, c)), (1, C(4, C(0, c))), (1, C(4, C(1, c)))]
        good, bad = certs(c, [h])
        r += [(1, C(3, I(i), x)) for i in (0, 1, 2) for x in good] + [(0, C(3, I(0), x)) for x in bad + certs(pk, [h])[0]] + [(0, C(2, pk)), (0, C(4, C(2, h))), (0, C(4, C(1, pk)))]
        for ga in (C(0, NONE, M([(I(0), I(44))]), some(h)), C(2, M([(c, I(5)), (pk, I(6))]), some(h)), C(1, NONE, C(0, I(11), I(0))), C(3, NONE), C(4, NONE, L([pk]), M([]), C(0, I(1), I(2))), C(5, NONE, C(0, some(h))), C(6)):
            for back in (pk, c): r += [(1, C(5, I(i), C(0, I(100_000_000_000), back, ga))) for i in (0, 1)]
    # not possible: things no ledger builds, only to see what the programs lean on
    r += [(0, x) for x in (C(0, d), C(2, d), C(3, I(0), d), C(4, d), C(5, I(0), d), C(3, I(0), some(d)), C(5, I(0), some(d)), C(0, some(d)), C(2, some(d)), C(0, I(0), some(d)), C(2, I(0), I(0), some(d)), C(3, I(0), C(0, some(d))))]
    return r
def around(ks, gaps):
    """ks sorted; gaps[i] strangers before ks[i], the last number after; half of them right next to the key"""
    ks = sorted(ks); r = set(ks); lo = 0
    for i, g in enumerate(gaps):
        hi = int.from_bytes(ks[i], 'big') if i < len(ks) else (1 << 224); lo_ = int.from_bytes(ks[i - 1], 'big') if i else -1
        for j in range(g):
            n = hi - 1 - j // 2 if j % 2 == 0 else lo_ + 1 + j // 2
            r.add(n.to_bytes(28, 'big'))
    return sorted(r)
KEYS = [key(c) for c in 'abcd'] + [b'\x05' + bytes(27), b'\xfa' + b'\xff' * 27]
ZERO, FULL = bytes(28), b'\xff' * 28
def signer_sets(o):
    if o in (ZERO, FULL): return [[], [o], [key('a')], sorted([key('a'), o]), sorted([key('a'), key('b'), o]), sorted([ZERO, FULL])]
    r = [[]]
    for on in (1, 0):
        for a in (0, 1, 2, 3, 6, 15):
            for b in (0, 1, 2, 5): s = around([o], [a, b]); r.append([x for x in s if on or x != o])
    return r
def common(d, good, bad, rg):
    """every redeemer, purpose, missing datum, unread field, whatever the contract; good = signers that open it"""
    for ss in (good, bad, []):
        for r in reds(d, ss or good): yield 1, ctx(spend(d), r, ss, rg, d)
        for z, r in enumerate((I(0), d, C(0, d), some(d), B(b''))):
            yield 1, ctx(spend(None), r, ss, rg)                                         # no datum: Plutus V3 may be spent without one
            for ok, i in others(d, ss or good)[z::1 if z == 0 and ss else 11]: yield ok, ctx(i, r, ss, rg, d)   # every one with a plain redeemer, a part of them with the odd ones
        yield 1, ctx(spend(d), I(0), ss, rg, f0=L([C(0, ref(1), out(adr(C(1, B(SELF)), C(0, B(good[0] if good else SELF))), 2_000_000, C(1, B(sha(b'h')))))]), f10=M([(B(sha(b'h')), d)]))   # datum by hash
        for _ in range(12):                                                              # the fields nobody should read
            j = [x for x in (d, some(d), L(map(B, good)), M([(B(k), d) for k in good]), I(rnd.randrange(-9, 1 << 70)), B(b''), C(1), rng(5, 6))]
            yield 1, ctx(spend(d), I(0), ss, rg, d, f1=L([C(0, ref(3), out(adr(C(0, B(KEYS[0]))), 5, C(2, rnd.choice(j))))]), f2=L([out(adr(C(1, B(SELF))), 5, C(2, rnd.choice(j)))] * rnd.randrange(3)), f3=I(rnd.randrange(1 << 40)), f9=M([(C(1, ref(i)), rnd.choice(j)) for i in range(rnd.randrange(1, 5))]), f14=rnd.choice([NONE, some(I(5))]), f15=rnd.choice([NONE, some(I(5))]), f4=M([(B(KEYS[1]), M([(B(b''), I(-4))]))]), f5=L([C(0, C(0, B(KEYS[2])), NONE)]))
def owner():
    for o in KEYS + [ZERO, FULL]:
        for s in signer_sets(o): yield 1, ctx(spend(B(o)), I(0), s, dat=B(o))
        
        if o != KEYS[2] and o != KEYS[3]: yield from common(B(o), around([o], [1, 1]) if o not in (ZERO, FULL) else [o], [key('z')], None)
    for x in (I(5), L([B(KEYS[0])]), C(0, B(KEYS[0])), B(b''), B(KEYS[0][:27]), M([]), some(some(B(KEYS[0])))): yield 0, ctx(spend(x), I(0), [KEYS[0]], dat=x)
OPENS = [0, 1, -1, 60_000, T, T + 1, (1 << 63) - 1, 1 << 63, (1 << 64) - 1, 1 << 64, (1 << 64) + 1, -(1 << 63), -(1 << 63) - 1, -(1 << 64), -(1 << 64) - 1, 10**40, -10**40, 1 << 600]
def timelock():
    for o in (KEYS[0], KEYS[4]):
        for op in OPENS:
            d = C(0, B(o), I(op))
            for lo in dict.fromkeys((None, op, op - 1, op + 1, 0, T, (1 << 63) + 5)):
                for hi in dict.fromkeys((None, op, op - 1, (lo or 0) + 1)):
                    if lo is not None and hi is not None and hi <= lo: continue
                    ok = (lo is None or lo >= 0) and (hi is None or hi >= 0)
                    for s in ([], [o], [key('z')], around([o], [1, 1]), [x for x in around([o], [2, 1]) if x != o]): yield ok, ctx(spend(d), I(0), s, rng(lo, hi), d)
        for s in signer_sets(o):
            for lo in (T - 1, T, None): d = C(0, B(o), I(T)); yield 1, ctx(spend(d), I(0), s, rng(lo, None), d)
        d = C(0, B(o), I(T))
        for rg in (rng(T, None), rng(T - 1, T + 5), rng(None, T + 5)): yield from common(d, around([o], [1, 1]), [key('z')], rg)
    a = KEYS[0]
    for x in (C(1, B(a), I(0)), C(1, I(3), B(a), I(0)), C(0, B(a), I(0), I(1)), C(0, B(a)), C(0), C(0, I(1), I(0)), C(0, B(a), B(b'')), B(a), L([B(a), I(0)]), C(2, B(a), I(0))): yield 0, ctx(spend(x), I(0), [a], rng(T, None), x)
def twothree():
    for trio in ([KEYS[0], KEYS[1], KEYS[2]], [KEYS[4], KEYS[5], KEYS[3]], [KEYS[0], num(KEYS[0], 1), num(KEYS[0], 2)], [ZERO, KEYS[1], FULL]):
        srt = sorted(trio)
        for gaps in itertools.product((0, 2), (0, 1, 3), (0, 1, 3), (0, 2)):
            if ZERO in trio and (gaps[0] or gaps[3]) or trio[1] == num(trio[0], 1) and (gaps[1] or gaps[2]): continue
            full = around(srt, gaps)
            for n in range(8):
                s = [x for x in full if x not in srt or n >> srt.index(x) & 1]
                for p in itertools.permutations(trio): d = L(map(B, p)); yield 1, ctx(spend(d), I(0), s, dat=d)
        for p in itertools.permutations(trio): d = L(map(B, p)); yield from common(d, sorted([p[0], p[2]]), sorted([p[1], key('z')]), None) if p == tuple(trio) and trio[0] in (KEYS[0], KEYS[4]) and trio[1] != num(KEYS[0], 1) else ()
    a, b, c = map(B, KEYS[:3])
    for x in (L([]), L([a]), L([a, b]), L([a, a, b]), L([a, a, a]), L([a, b, c, B(KEYS[3])]), L([a, b, I(1)]), L([I(1), a, b]), C(0, a, b, c), a):
        for s in ([], KEYS[:1], sorted(KEYS[:2]), sorted(KEYS[:3])): yield 0, ctx(spend(x), I(0), s, dat=x)
def secret():
    words = [b'', b'a', b'open sesame', bytes(28), sha(b'open sesame'), sha(sha(b'a')), b'\0', b'\0\0'] + [bytes([7]) * n for n in (31, 32, 33, 55, 56, 63, 64, 65, 127, 128, 129, 1000, 14_000)]
    for w in words:
        for h in dict.fromkeys([sha(w), sha(w + b'\0'), sha(sha(w)), sha(b''), w if len(w) == 32 else ZERO + b'abcd', num(sha(w)[:28], 1) + sha(w)[28:], sha(w)[:31] + bytes([sha(w)[31] ^ 1])]):
            d = B(h)
            for r in (B(w), B(h), B(b''), B(sha(h)), I(0), I(int.from_bytes(w[:40], 'big')), L([B(w)]), L([]), C(0, B(w)), some(B(w)), C(1, B(w)), M([(B(w), B(w))]), M([]), d, spend(d), L([B(w[:64]), B(w[64:])])):
                for s in ([], [KEYS[0]]): yield 1, ctx(spend(d), r, s, dat=d)
                if len(w) < 100: yield 1, ctx(spend(None), r, [])
                if w in (b'', b'open sesame', sha(b'open sesame')) and h in (sha(w), w):
                    for ok, i in others(d, [])[::7] + others(d, [])[-12:]: yield ok, ctx(i, r, [], dat=d)
    d = B(sha(b'a')); yield from common(d, [KEYS[0]], [KEYS[1]], None)
    for ok, i in others(d, [KEYS[0]]): yield ok, ctx(i, B(b'a'), [KEYS[0]], dat=d)
    for x in (I(0), L([d]), C(0, d), B(b''), B(sha(b'a')[:31]), some(d)): yield 0, ctx(spend(x), B(b'a'), [], dat=x)
GEN = {'owner': owner, 'time-lock': timelock, 'two-of-three': twothree, 'secret': secret}
MUT = {'owner': [
  ('only the first signer counts', '(case r [s s]) unit', 'error unit'), ('branches swapped', '(case r [s s]) unit', 'unit (case r [s s])'), ('nobody signing opens', '[g g]))', '[g g] unit))'),
  ('end of the signers opens', '(case r [s s])', '(case r [s s] unit)'), ('the first signer is skipped', '[#unListData [#headList (case [#unConstrData tx] (\\ t [#dropList 8]))]]', '[#tailList [#unListData [#headList (case [#unConstrData tx] (\\ t [#dropList 8]))]]]'),
  ('purpose not checked (second field of anything)', '(case [#unConstrData (case rest (\\ t #headList))] #dropList)', '(case [#unConstrData (case rest (\\ t #headList))] (\\ t #tailList))')],
 'time-lock': [('start must be later than opens', '#lessThanInteger', '#lessThanEqualsInteger'), ('time not checked', '#headList)))] s) s]', '#headList #headList)))] s) s]'), ('the end instead of the start', '[g [g [#unConstrData range]]]', '[g [g (case [#unConstrData range] (\\ q f f))]]'),
  ('comparison the other way round', '(case [#lessThanInteger [#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))] [#unIData [#headList r9]]] #headList)', '(case [#lessThanInteger [#unIData [#headList r9]] [#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))]] #headList)'),
  ('only the first signer counts', '(case r s)', 'error'), ('end of the signers opens', '(case r s)', '(case r s (\\ q unit))'), ('no guard on the tag of what stands for the datum', 'g))] #dropList)', 'g))] (\\ q f f))')],
 'two-of-three': [('one is enough', '', ''), ('all three needed', '', ''), ('only the first two signers count', '(case m [e e])', 'error'), ('only the first key counts', '(case n [h h] (case m [e e]))', '(case m [e e])'),
  ('only the first two keys count', '(case n [h h] (case m [e e]))', '(case n (\\ y2 n2 (case [#equalsByteString [#unBData x] [#unBData y2]] (case m [e e]) m)))'), ('the end of the signers is a hit', '(case m [e e])', '(case m [e e] nil)'), ('the second search starts anywhere, end included', '[go go]) [go go])', '[go go]) [go go] nil)')],
 'secret': [('answers swapped', 'error unit))', 'unit error))'), ('the hash itself is the word', '[#sha2_256 [#unBData w]]', '[#unBData w]'), ('anything but a spend opens', '#headList))]]) error)) error)', '#headList))]]) true)) error)'), ('not the word opens when too big a hash', '#equalsByteString', '#lessThanEqualsByteString'), ('purpose not checked (last field of anything)', '(case [#unConstrData i] #dropList)', '(case [#unConstrData i] (\\ t f (case f (\\ a b (case b (\\ c d b) f)))))')]}
def mutants(n):
    s = (C3 / SRC[n]).read_text()
    for name, a, b in MUT[n]:
        if name == 'one is enough': m = s.replace('(case (case [#unListData', '(case [#unListData').replace('[go go]) [go go])', '[go go])')
        elif name == 'all three needed': m = s.replace('(case (case [#unListData', '(case (case (case [#unListData').replace('[go go]) [go go])', '[go go]) [go go]) [go go])')
        else: m = s.replace(a, b, 1)
        assert m != s, name
        yield name, m
def prog(src):
    f = Path(tempfile.mkdtemp()) / 'm.src'; f.write_text(src); return engine.Program(f)
def ans(p, c):
    try: return engine.run(p.f, c)
    except engine.Over: return 'over'
def answers(names):
    sys.stdout.reconfigure(line_buffering=True)
    for n in names:
        src = (C3 / SRC[n]).read_text(); ours, ref = prog(src), engine.Program(C3 / n / 'ours.hex'); seen = {}
        for ok, c in GEN[n](): b = cbor(c); seen[b] = seen.get(b, 0) or int(ok)
        rows = [(b, ok, uncbor(b)) for b, ok in seen.items()]; A = [ans(ref, c) for _, _, c in rows]; O = [ans(ours, c) for _, _, c in rows]
        f = Path(tempfile.mkdtemp()) / 'x'; f.write_text(json.dumps([ref.hex, tohex.tohex(src)]) + '\n' + '\n'.join(b.hex() for b, _, _ in rows) + '\n')
        S = [json.loads(l) for l in subprocess.run(['node', str(H / 'sc.mjs'), str(f)], capture_output=True, text=True, check=True).stdout.split('\n') if l]; assert len(S) == len(rows)
        eng = sum((s[i][0] == 1) != (x is not None) or (x is not None and list(engine.units(x)) != s[i][1:]) for s, a, o in zip(S, A, O) for i, x in ((0, a), (1, o)))
        dif = [(ok, i) for i, (_, ok, _) in enumerate(rows) if S[i][0][0] != S[i][1][0]]; good = sum(ok for _, ok, _ in rows)
        print(f'\n== {n} {SRC[n]}: {len(rows)} contexts, {good} the ledger allows ({sum(1 for i, r in enumerate(rows) if r[1] and S[i][0][0])} opened by theirs). HOLES: {sum(ok for ok, _ in dif)}. Notes (impossible or odd datum) that differ: {sum(1 - ok for ok, _ in dif)}. engine.py against scalus: {eng} different')
        for ok, i in dif[:12] if any(ok for ok, _ in dif) else dif[:6]: c = rows[i][2]; print('  HOLE' if ok else '  note', 'theirs', S[i][0][0], 'ours', S[i][1][0], 'signers', c.v[1][0].v[1][8], 'info', str(c.v[1][2])[:260])
        for name, m in mutants(n):
            p = prog(m); w = [i for i, (_, ok, c) in enumerate(rows) if ok and (ans(p, c) is None) != (A[i] is None)]; w0 = [i for i, (_, ok, c) in enumerate(rows) if not ok and (ans(p, c) is None) != (A[i] is None)]
            print(f"  mutant {'caught' if w else 'MISSED'}: {name}: {len(w)} possible contexts, {len(w0)} notes; opens wrongly on {sum(A[i] is None for i in w)}")
CM, CU = 16_500_000, 10_000_000_000
def configs(n):
    """(name, datum, redeemer, signers, range) of runs that open, for costs: every place of the keys among N signers, up to more than a transaction holds"""
    st = lambda k: [num(ZERO, 1000 + j) for j in range(k)]                               # strangers, sorted
    if n == 'secret':
        for k in (*range(0, 130), 500, 1000, 5000, 16_000): w = bytes(k); yield f'word of {k}', B(sha(w)), B(w), [], None
    elif n != 'two-of-three':
        for N in (1, 2, 3, 5, 6, 7, 8, 20, 60, 123, 124, 200):
            for p in sorted({0, 1, 2, 3, 4, 5, 6, 7, N // 2, N - 2, N - 1} & set(range(N))):
                s = st(N); o = s[p]
                if n == 'owner': yield f'{p} before the owner of {N}', B(o), I(0), s, None
                else:
                    for op, lo in ((0, 0), (T, T), (T, T + 5), (1, (1 << 64) - 1), (-(1 << 64), T), (-10**40, T)): yield f'{p} before the owner of {N}, opens {op}', C(0, B(o), I(op)), I(0), s, rng(lo, None)
    else:
        for N in (2, 3, 4, 5, 6, 30, 122, 123, 124, 200):
            ps = range(N) if N < 7 else sorted({0, 1, N // 2, N - 2, N - 1}); s = st(N); far = [FULL, b'\xfe' + FULL[1:], ZERO]
            for a, b in itertools.combinations(ps, 2):
                for t in [s[c] for c in ps if c > b] + far[:1] + far[2:]:
                    for q in itertools.permutations((s[a], s[b], t)): yield f'keys at {a}, {b}, {s.index(t) if t in s else "missing"} of {N}, datum order {[q.index(x) for x in (s[a], s[b], t)]}', L(map(B, q)), I(0), s, None
def budget():
    allc = []
    for n in SRC:
        o, r = engine.Program(C3 / SRC[n]), engine.Program(C3 / n / 'ours.hex'); rows = []
        for name, d, red, s, rg in configs(n):
            c = ctx(spend(d), red, s, rg, d); x, y = ans(r, c), ans(o, c); assert x and y, (n, name); rows.append((name, *engine.units(x), *engine.units(y)))
        allc += [(n, *x) for x in rows]
        dm = [x for x in rows if x[3] > x[1]]; dc = [x for x in rows if x[4] > x[2]]
        print(f'\n== {n}: {len(rows)} arrangements that open. ours dearer in mem: {len(dm)}, in cpu: {len(dc)}')
        if dm or dc: print('   first dearer (name, theirs mem, cpu, ours mem, cpu):', min(dm, key=lambda x: x[2]) if dm else '-', min(dc, key=lambda x: x[2]) if dc else '-'); print('   most:', max(dc or dm, key=lambda x: x[4] - x[2]))
        safe(n, [(n, *x) for x in rows])
    FIT = lambda x: not (x[0] == 'secret' and int(x[1].split()[-1]) > 1000) and not x[1].endswith('of 200') and ' of 200,' not in x[1]
    safe('any mix of these four, up to 124 signers, words up to 1,000 bytes (longer ones add at most 0.5% of the cpu, 16 kB in all)', [x for x in allc if FIT(x)])
    print('\n== from how many strangers on one lock of ours is dearer')
    ev = {}
    for n in ('owner', 'time-lock', 'two-of-three'):
        o, q = engine.Program(C3 / SRC[n]), engine.Program(C3 / n / 'ours.hex'); first = [None, None]
        for k in range(260):
            s = [num(ZERO, 1000 + j) for j in range(k)] + [FULL]; w = s[-1]
            if n == 'two-of-three': s = [ZERO] + s; d = L([B(ZERO), B(w), B(b'\xfe' + w[1:])]); ds = [L(map(B, p)) for p in itertools.permutations([x.v for x in d.v])]
            else: ds = [B(w) if n == 'owner' else C(0, B(w), I(T))]
            for d in ds:
                c = ctx(spend(d), I(0), s, rng(T, None), d); x, y = engine.units(ans(q, c)), engine.units(ans(o, c))
                if k == 121: ev[n] = ev.get(n, []) + [(cbor(c).hex(), x, y)]
                for i in (0, 1):
                    if first[i] is None and y[i] > x[i]: first[i] = k
        print(f'   {n}: mem from {first[0]}, cpu from {first[1]} (None: never up to 259); with 121 strangers theirs {ev[n][0][1]}, ours {ev[n][0][2]}')
        f = Path(tempfile.mkdtemp()) / 'x'; f.write_text(json.dumps([q.hex, tohex.tohex((C3 / SRC[n]).read_text())]) + '\n' + '\n'.join(x[0] for x in ev[n]) + '\n')
        S = [json.loads(l) for l in subprocess.run(['node', str(H / 'sc.mjs'), str(f)], capture_output=True, text=True, check=True).stdout.split('\n') if l]
        print('   the same on scalus:', all(a == [1, *x] and b == [1, *y] for (a, b), (_, x, y) in zip(S, ev[n])))
    N = max(n for n in range(200) if 3 + 1 + 38 + 2 + 6 + 38 + 1 + 2 + 30 * n + 35 + 1 + 1 + 2 + 101 * n + 1 + 1 + 13 <= 16384); print('   signers that fit in a transaction with one lock:', N)
    for n in ('owner', 'time-lock'):
        o, q = engine.Program(C3 / SRC[n]), engine.Program(C3 / n / 'ours.hex'); best = None
        for k in range(1, 123):
            t = [num(ZERO, 1000 + j) for j in range(k)] + [FULL]; d = B(FULL) if n == 'owner' else C(0, B(FULL), I(T)); c = ctx(spend(d), I(0), t, rng(T, None), d); x, y = engine.units(ans(q, c)), engine.units(ans(o, c))
            l = min((15_000 - 170 - 131 * (k + 1)) // 52, CM * 3 // 4 // x[0])                # 1,300 bytes and a quarter of the memory left for the other script
            if l > 0 and (best is None or l * (y[1] - x[1]) > best[0]): best = (l * (y[1] - x[1]), l, k, x, y)
        g, l, k, x, y = best; print(f'   beside a foreign script: {l} {n} locks, {k + 1} signers, the last owns them all: theirs {l * x[0]} mem {l * x[1]} cpu, ours {l * y[0]} mem {l * y[1]} cpu; a foreign script using between {CU - l * y[1]} and {CU - l * x[1]} cpu and at most {CM - l * x[0]} mem fits beside theirs only. About {170 + 131 * (k + 1) + 52 * l} bytes without it')
def safe(what, rows):
    """If some share l has ours <= l * theirs mem + (1 - l) * theirs cpu (each as a part of the limit) for every run, then whatever fits with theirs fits with ours, for any number of locks and any size of transaction."""
    for nm, k in (('mem', 4), ('cpu', 5)):
        lim = (CM, CU)[k - 4]; best = min((max(x[k] / lim / (l / 1000 * x[2] / CM + (1 - l / 1000) * x[3] / CU) for x in rows), l) for l in range(0, 1001, 5))
        w = max(rows, key=lambda x: x[k] / lim / (best[1] / 1000 * x[2] / CM + (1 - best[1] / 1000) * x[3] / CU))
        print(f'   {what}, {nm}: a batch that just fits theirs takes at most {best[0]:.1%} of the limit with ours (weight {best[1] / 1000} on their mem), worst run: {w}')
if __name__ == '__main__' and sys.argv[1] == 'answers': answers(sys.argv[2:] or list(SRC))
if __name__ == '__main__' and sys.argv[1] == 'budget': budget()
if __name__ == '__main__' and sys.argv[1] == 'count':
    for n in SRC: print(n, sum(1 for _ in GEN[n]()))
