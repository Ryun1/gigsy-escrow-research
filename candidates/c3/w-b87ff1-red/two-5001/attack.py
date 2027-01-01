"""attack.py answers PART PARTS | mutants | budget. Reuses ../../w-0d26ba-red/sign (contexts and scalus runner). Classes:
std = the ledger can make it, datum absent or three different 28-byte keys; odd = the ledger can make it, any other datum; imp = no ledger makes it."""
import sys, json, itertools, random, subprocess, tempfile, collections
sys.dont_write_bytecode = True
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / 'w-0d26ba-red/sign'))
_a = sys.argv; sys.argv = ['x', 'none']; import attack as A; sys.argv = _a
from attack import C, I, B, L, M, NONE, some, ctx, spend, num, key, engine, cbor, uncbor, tohex, ans, prog
SRC = (H / 't.src').read_text(); REF = engine.Program(A.C3 / 'two-of-three/ours.hex'); OURS = prog(SRC); rnd = random.Random(5001)
def cls(c, ok):
    s = [x.v for x in c.v[1][0].v[1][8].v]
    if any(len(x) != 28 for x in s) or any(a >= b for a, b in zip(s, s[1:])): return 'imp'
    i = c.v[1][2]
    if i.v[0] != 1 or len(i.v[1]) != 2: return 'std' if ok else 'imp'
    o = i.v[1][1]
    if o.v[0] == 1 and not o.v[1]: return 'std'
    if o.v[0] != 0 or len(o.v[1]) != 1: return 'imp'
    d = o.v[1][0]
    return 'std' if d.k == 'L' and len(d.v) == 3 and all(x.k == 'B' and len(x.v) == 28 for x in d.v) and len({x.v for x in d.v}) == 3 else 'odd'
def sp(ks, s, red=I(0)): d = L([B(k) for k in ks]) if isinstance(ks, (list, tuple)) else ks; return 1, ctx(spend(d), red, s, dat=d)
def flip(k, i): b = bytearray(k); b[i] ^= 1; return bytes(b)
def gen():
    yield from A.twothree()
    a, b, c, x, y, z = ks = [key(q) for q in ('a', 'b', 'c', 'x', 'y', 'fourth')]
    subs = [sorted(q) for n in range(6) for q in itertools.combinations((a, b, c, x, y), n)]
    for n in range(5):                                                        # every datum of 0 to 4 keys over a, b, c (repeats too), every set of signers
        for d in itertools.product((a, b, c), repeat=n):
            for s in subs: yield sp(d, s)
    for s in subs: yield sp((a, b, c, x), s); yield sp((a, b, c, x, y, z), s); yield sp((x, a, a, b, y), s)
    for n in range(5):                                                        # unsorted and repeated signers: impossible
        for s in itertools.product((a, b, c, x), repeat=n): yield sp((a, b, c), list(s)); yield sp((c, a, a), list(s))
    near = [flip(k, i) for k in (a, b, c) for i in (0, 1, 13, 26, 27)]        # strangers one bit away from a key
    for t in itertools.permutations((a, b, c)):
        for n in range(4):
            for on in itertools.combinations(t, n):
                yield sp(t, sorted([*on, *near]))
                for q in near: yield sp(t, sorted([*on, q]))
    for _ in range(3500):                                                     # 0 to 30 others anywhere, all three keys anywhere among them
        n = rnd.randrange(31); al = sorted({rnd.randbytes(28) for _ in range(n + 3)}); t = rnd.sample(al, 3); m = rnd.randrange(8)
        yield sp(t, [q for q in al if q not in t or m >> t.index(q) & 1], rnd.choice([I(0), L([]), B(al[0]), C(0, L(map(B, t)))]))
    for n in (0, 1, 2, 5, 12, 30):                                            # every pair of places
        al = [num(A.ZERO, 50 + 3 * j) for j in range(n + 2)]
        for i, j in itertools.combinations(range(n + 2), 2):
            t = rnd.sample([al[i], al[j], A.FULL], 3); yield sp(t, al); yield sp(t, [q for q in al if q != al[i]])
    odd = [b'', b'\1', a[:27], a + b'\0', bytes(32), a + b]
    for k in odd:
        for d in itertools.permutations((k, a, b)):
            for s in subs[:20]: yield sp(d, s)
    for v in (I(1), L([]), L([B(a)]), C(0), M([]), some(B(a))):               # an element that isn't bytes, in every place
        for p in range(4):
            e = [B(a), B(b), B(c)]; e.insert(p, v)
            for dd in (L(e), L(e[:3]), L(e[:2])):
                for s in subs: yield sp(dd, s)
    k3 = L([B(a), B(b), B(c)])
    for dd in (I(3), B(a), B(b''), M([]), M([(B(a), B(b))]), M([(B(a), B(a)), (B(b), B(b))]), C(0, *k3.v), C(0, k3), C(1, k3), some(some(k3)), C(1), L([k3]), L([k3, k3, k3])):
        for s in subs: yield sp(dd, s)
    for s in ([a, b], sorted([a, b, c]), [a], []):                             # a spend's option with odd shapes, and context fields that look like signers
        s = sorted(s)
        for o in (C(2, k3), C(0, k3, k3), C(1, k3), C(0), C(0, I(0), k3)): yield 0, ctx(C(1, A.ref(1), o), I(0), s)
        yield 0, ctx(C(1, A.ref(1), some(k3), k3), I(0), s)
        S = L(map(B, sorted([a, b, c])))
        for f in ('f0', 'f1', 'f2', 'f5', 'f6', 'f7', 'f9', 'f10', 'f12', 'f13'): yield 0, ctx(spend(k3), I(0), s, dat=k3, **{f: S})
        for r in (k3, S, some(k3), spend(k3)): yield 1, ctx(spend(L([B(x), B(y), B(z)])), r, s); yield 1, ctx(spend(None), r, s)
        for n in range(1, 6):                                                 # several inputs and redeemers of this script
            yield 1, ctx(spend(k3), I(0), s, dat=k3, f0=L([C(0, A.ref(i), A.out(A.adr(C(1, B(A.SELF))), 2_000_000, C(2, k3 if i == 1 else L([B(x), B(y), B(z)])))) for i in range(1, n + 1)]), f9=M([(C(1, A.ref(i)), I(i)) for i in range(1, n + 1)]))
        for ok, i in A.others(k3, s): yield ok, ctx(i, k3, s, dat=k3)
def rows():
    seen = {}
    for ok, c in gen():
        b = cbor(c); k = cls(c, ok); q = seen.get(b); seen[b] = k if q is None or k != 'imp' else q
    return list(seen.items())
def scal(hexes, cs, caff=()):
    f = Path(tempfile.mkdtemp()) / 'x'; f.write_text(json.dumps(hexes) + '\n' + '\n'.join(cs) + '\n')
    S = [json.loads(l) for l in subprocess.run(['node', str(A.H / 'sc.mjs'), str(f)], capture_output=True, text=True, check=True).stdout.split('\n') if l]; assert len(S) == len(cs); return S
def answers(p, n):
    R = rows()[p::n]; S = scal([REF.hex, (H / 't.hex').read_text().strip()], [b.hex() for b, _ in R]); T = collections.Counter(); ex = {}; eng = 0
    for (b, k), s in zip(R, S):
        c = uncbor(b); r = [ans(REF, c), ans(OURS, c)]
        eng += any((s[i][0] == 1) != (r[i] is not None) or r[i] is not None and list(engine.units(r[i])) != s[i][1:] for i in (0, 1))
        i = c.v[1][2]; o = s[0][0] * 2 + s[1][0]; why = ''
        if s[0][0] != s[1][0]:
            try:
                e = i.v[1][1].v[1][0].v; bs = [x.v for x in e if x.k == 'B']; sg = {x.v for x in c.v[1][0].v[1][8].v}
                hit = [x for x in bs if x in sg]; why = ('repeated key' if len(hit) > len(set(hit)) else 'no repeat') + ('' if len(bs) == len(e) else ', an element that is not bytes')
            except Exception: why = 'shape'
            ex.setdefault((k, o, why), (str(i)[:300], [x.v.hex()[:6] for x in c.v[1][0].v[1][8].v]))
        T[k, ('both refuse', 'OURS ONLY', 'THEIRS ONLY', 'both open')[o], why] += 1
    print(json.dumps({'n': len(R), 'engine_vs_scalus': eng, 'T': [[*k, v] for k, v in sorted(T.items())], 'ex': [[*map(str, k), v] for k, v in ex.items()]}, default=str))
SIG = '[#unListData [#headList (case [#unConstrData v4] (\\ v9 [#dropList 8]))]]'; REC = '(case v15 [v6 v10])'; KEY = '[#unListData (case [#unConstrData [#headList (case [#unConstrData (case v5 (\\ v18 #headList))] #dropList)]] (\\ v19 #headList))]'; EQ = '[#equalsByteString [#unBData v13] [#unBData v11]]'; TWO = f'(case (case {SIG} v7) v7)'; NEXT = '(case v12 [v10 v10] (\\ v14 v15 (case v15 [v6 v10])))'
MUT = [('one is enough', TWO, f'(case {SIG} v7)'), ('three needed', TWO, f'(case {TWO} v7)'), ('no second signer needed (end of list opens)', TWO, f'(case (case {SIG} v7) v7 nil)'), ('end of the signers is a hit', REC, '(case v15 [v6 v10] nil)'),
 ('second search starts from the beginning', TWO, f'[(\\ u (case {SIG} v7)) (case {SIG} v7)]'), ('a signer stays in the list after its hit', '(\\ v16 v16)', '(\\ v16 [#mkCons v13 v16])'), ('a hit also skips the next signer', '(\\ v16 v16)', '(\\ v16 [#tailList v16])'),
 ('branches swapped', f'[{NEXT} v13] (\\ v16 v16)', f'(\\ v16 v16) [{NEXT} v13]'), ('only the first key counts', NEXT, '(\\ v14 v15 (case v15 [v6 v10]))'), ('only the first two keys count', NEXT, '(case v12 (\\ k r s (case [#equalsByteString [#unBData s] [#unBData k]] (\\ v15 (case v15 [v6 v10])) (\\ w w))) (\\ v14 v15 (case v15 [v6 v10])))'),
 ('first key skipped', KEY, f'[#tailList {KEY}]'), ('first signer skipped', SIG, f'[#tailList {SIG}]'), ('a miss skips the next signer', REC, '(case [#tailList v15] [v6 v10])'), ('no signer after a miss', REC, 'error'),
 ('after a miss any next signer is a hit', REC, '(case v15 (\\ q r r))'), ('<= for =', '#equalsByteString', '#lessThanEqualsByteString'), ('< for =', '#equalsByteString', '#lessThanByteString'), ('key compared with itself', EQ, '[#equalsByteString [#unBData v11] [#unBData v11]]'), ('signer compared with itself', EQ, '[#equalsByteString [#unBData v13] [#unBData v13]]'),
 ('only the length compared', EQ, '[#equalsInteger [#lengthOfByteString [#unBData v13]] [#lengthOfByteString [#unBData v11]]]'), ('last byte ignored', EQ, '[#equalsByteString [#sliceByteString 0 27 [#unBData v13]] [#sliceByteString 0 27 [#unBData v11]]]'), ('first byte ignored', EQ, '[#equalsByteString [#sliceByteString 1 40 [#unBData v13]] [#sliceByteString 1 40 [#unBData v11]]]'),
 *[(f'field {n} for the signers', '#dropList 8', f'#dropList {n}') for n in (0, 1, 2, 5, 7, 9, 12, 13)], ('keys from the redeemer', KEY, '[#unListData [#headList v5]]'), ('redeemer read as the purpose', '(case v5 (\\ v18 #headList))', '(case v5 (\\ v18 w v18))'),
 ('purpose not checked (second field of anything)', '#headList))] #dropList)', '#headList))] (\\ t #tailList))'), ('equalsData for the comparison', EQ, '[#equalsData v13 v11]'), ('option tag checked too', KEY, '[#unListData [#headList (case [#unConstrData [#headList (case [#unConstrData (case v5 (\\ v18 #headList))] #dropList)]] #dropList)]]')]
def mutants():
    R = [(k, uncbor(b)) for b, k in rows()]; O = [ans(OURS, c) is None for _, c in R]; X = [ans(REF, c) is None for _, c in R]; got = 0
    for name, a, b in MUT:
        assert SRC.count(a) == 1, (name, SRC.count(a)); p = prog(SRC.replace(a, b)); T = collections.Counter(); opens = 0
        for (k, c), o, x in zip(R, O, X):
            r = ans(p, c); r = r is None or r == 'over'
            if r != o: T[k] += 1; T[k + ' against theirs'] += r != x; opens += k == 'std' and not r
        got += T['std'] > 0; print('caught' if T['std'] else 'MISSED', name, dict(T), 'opens wrongly', opens, flush=True)
    print(got, 'of', len(MUT))
def budget():
    U = engine.units; CM, CU = A.CM, A.CU
    def cost(p, d, s): r = ans(p, ctx(spend(d), I(0), s, dat=d)); assert r not in (None, 'over'), 'budget or refusal'; return U(r)
    top = {}; cs = []; tab = []; al = [num(A.ZERO, 1000 + j) for j in range(252)]
    for N in (*range(2, 13), 20, 26, 30, 60, 123, 124, 200, 252):
        ps = range(N) if N < 13 else sorted({0, 1, N // 2, N - 2, N - 1}); w = []
        for i, j in itertools.combinations(ps, 2):
            for t in ([al[k] for k in ps if k > j][:2] + [A.FULL, A.ZERO]):
                for q in itertools.permutations((al[i], al[j], t)): d = L(map(B, q)); w.append((cost(REF, d, al[:N]), cost(OURS, d, al[:N]), d))
        m = [max(x[o][u] for x in w) for o in (0, 1) for u in (0, 1)]; top[N] = m; best = max(w, key=lambda x: x[1][0]); cs.append((cbor(ctx(spend(best[2]), I(0), al[:N], dat=best[2])).hex(), best[0], best[1]))
        # smallest batch: L equal locks where ours is over a limit and theirs, with the same datum, is not
        gap = min((l for x in w for l in [min(CM // x[1][0], CU // x[1][1]) + 1] if l * x[0][0] <= CM and l * x[0][1] <= CU), default=None)
        tab.append((N, len(w), 'worst theirs', m[:2], 'ours', m[2:], '12 locks: %.1f%% mem %.1f%% cpu' % (1200 * m[2] / CM, 1200 * m[3] / CU), 'gap from locks', gap))
    for x in tab: print(*x)
    S = scal([REF.hex, (H / 't.hex').read_text().strip()], [x[0] for x in cs]); print('worst of each size the same on scalus:', all(a == [1, *x] and b == [1, *y] for (a, b), (_, x, y) in zip(S, cs)))
if __name__ == '__main__':
    {'answers': lambda: answers(int(sys.argv[2]), int(sys.argv[3])), 'mutants': mutants, 'budget': budget, 'count': lambda: print(len(rows()), collections.Counter(k for _, k in rows()))}[sys.argv[1]]()
