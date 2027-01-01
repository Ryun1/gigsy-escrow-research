"""spares.py: the owner's three spare programs against the organiser's: contexts (all on scalus), budget, mutants. Context builders in ../attack.py."""
import sys, json, itertools, random, subprocess, tempfile
from pathlib import Path
what = sys.argv[1:]; sys.argv = ['attack.py', 'none']; K = Path(__file__).resolve().parent; sys.path.insert(0, str(K.parent)); import attack as A, engine
from attack import B, I, L, C, M, ctx, spend, cbor, some, NONE, ref as REF, num, ZERO, FULL, KEYS
sys.stdout.reconfigure(line_buffering=True); rnd = random.Random(11)
P = {'j-datum-in-self': 'x-f4d10f/owner-new/j-datum-in-self.src', 'n-nil-eaten-by-hit': 'x-f4d10f/owner-new/n-nil-eaten-by-hit.src', 'c3-bytes-key-outside': 'owner/w-0d26ba/c3-bytes-key-outside.src'}
S = {n: (A.C3 / f).read_text() for n, f in P.items()}; ref = engine.Program(A.C3 / 'owner/ours.hex')
def more():
    for o in (KEYS[0], KEYS[4]):
        d = B(o); lo = int.from_bytes(o, 'big')
        for n in (1, 2, 5, 40, 122, 123):                                               # long lists of signers, the owner in every sort of place or missing
            for p in sorted({0, 1, n // 2, n - 1, n}):
                s = {rnd.randrange(lo).to_bytes(28, 'big') for _ in range(p)} | {rnd.randrange(lo + 1, 1 << 224).to_bytes(28, 'big') for _ in range(n - p)}
                yield 1, ctx(spend(d), I(0), sorted(s | {o}), dat=d); yield 1, ctx(spend(d), I(0), sorted(s), dat=d)
        for r in (I(0), spend(d), C(1, d, some(d)), L([d]), some(d)):                    # leftovers behind the datum, and other lengths: no ledger builds these
            for ss in ([o], [], [KEYS[1]]):
                for i in (C(1, REF(1), some(d), d), C(1, REF(1), some(d), I(0), I(1)), C(1, REF(1), C(0, d, I(1))), C(1, some(d)), C(1), C(0), C(0, some(d), I(1)), C(2, I(0), I(0), some(d), d), C(3, I(0), I(0), I(0), some(d)), C(1, REF(1), C(1, d)), C(1, REF(1), d), C(1, REF(1), L([d]))): yield 0, C(0, *ctx(spend(d), r, ss, dat=d).v[1][:2], i)
                yield 1, ctx(spend(None), r, ss); yield 1, ctx(spend(d), r, ss, dat=d)
def rows():
    seen = {}
    for g in (A.owner(), more()):
        for ok, c in g: q = seen.setdefault(cbor(c), [int(ok), c]); q[0] = q[0] or int(ok)
    return list(seen.items())
def contexts(R, t):
    f = Path(tempfile.mkdtemp()) / 'x'; f.write_text(json.dumps([ref.hex] + [A.tohex.tohex(s) for s in S.values()]) + '\n' + '\n'.join(b.hex() for b, _ in R) + '\n')
    V = [json.loads(l) for l in subprocess.run(['node', str(A.H / 'sc.mjs'), str(f)], capture_output=True, text=True, check=True).stdout.split('\n') if l]; assert len(V) == len(R)
    print(f'{len(R)} contexts, all on scalus, {sum(q[0] for _, q in R)} possible, {sum(v[0][0] for v, r in zip(V, R) if r[1][0])} of those opened by theirs')
    for j, (n, s) in enumerate(S.items(), 1):
        p = A.prog(s); d = [i for i, v in enumerate(V) if v[0][0] != v[j][0]]; bad = 0
        for (_, q), v in zip(R, V): x = A.ans(p, q[1]); bad += (x is not None) != (v[j][0] == 1) or x is not None and list(engine.units(x)) != v[j][1:]
        k = {}
        for (_, q), v in zip(R, V):
            if q[0]: i = q[1].v[1][2].v; z = k.setdefault('mint spend withdraw certificate vote proposal'.split()[i[0]] + (' without a datum' if i[0] == 1 and i[1][1].v[0] else ''), [0, 0, 0]); z[0] += 1; z[1] += v[0][0]; z[2] += v[j][0]
        print(f'== {n}: HOLES {sum(R[i][1][0] for i in d)}, notes {sum(1 - R[i][1][0] for i in d)}, engine against scalus {bad} different; possible [contexts, theirs opens, ours opens]: {k}')
        for i in sorted(d, key=lambda i: -R[i][1][0])[:4]: print('     differs, possible' if R[i][1][0] else '     note', 'theirs', V[i][0][0], 'ours', V[i][j][0], str(R[i][1][1].v[1][2])[:170])
def budget():
    st = lambda k: [num(ZERO, 1000 + j) for j in range(k)]; f = lambda p, k, after=0: engine.units(A.ans(p, ctx(spend(B(num(ZERO, 5000))), I(0), st(k) + [num(ZERO, 5000)] + [num(ZERO, 6000 + j) for j in range(after)], dat=B(num(ZERO, 5000)))))
    def line(p):
        a, b = f(p, 0), f(p, 1); s = tuple(y - x for x, y in zip(a, b)); assert all(f(p, k, z) == (a[0] + k * s[0], a[1] + k * s[1]) for k in (2, 7, 50, 123, 250) for z in (0, 1, 60)); return a, s
    ta, ts = line(ref); print('theirs: one lock', ta, 'and a stranger before the owner', ts)
    for n, s in S.items():
        p = A.prog(s); a, d = line(p); fr = [next((k for k in range(2000) if a[u] + k * d[u] > ta[u] + k * ts[u]), None) for u in (0, 1)]
        print(f'== {n}: one lock {a}, a stranger {d}; dearer than theirs from this many strangers (mem, cpu): {fr}; each part at most {max(a[0] / ta[0], d[0] / ts[0]):.1%} of their mem, {max(a[1] / ta[1], d[1] / ts[1]):.1%} of their cpu')
        rw = []
        for nm, dt, red, sg, rg in A.configs('owner'): c = ctx(spend(dt), red, sg, rg, dt); rw.append(('', nm, *engine.units(A.ans(ref, c)), *engine.units(A.ans(p, c))))
        A.safe('owner locks alone', rw)
OP = '(case [#unConstrData (case rest (\\ t #headList))] #dropList)'; KEY = '(case [#unConstrData d] (\\ t #headList))'; LASTF = '(\\ q f (case f (\\ a b (case b (\\ e u b) f))))'
COMMON = [('only the first signer counts', '(case r [s s])', 'error'), ('nobody signing opens', '[g g]))', None), ('the first signer is skipped', '[#unListData [#headList (case [#unConstrData tx] (\\ t [#dropList 8]))]]', '[#tailList [#unListData [#headList (case [#unConstrData tx] (\\ t [#dropList 8]))]]]'),
          ('the redeemer read as the info', '(case rest (\\ t #headList))', '(case rest (\\ a b a))'), ('first field, whatever the purpose', OP, OP.replace('#dropList', '(\\ a b b)')), ('last field, whatever the purpose', OP, OP.replace('#dropList', LASTF))]
def muts(n):
    s = S[n]; hit = '(\\ n unit)' if n[0] == 'n' else 'unit'; r = []
    for nm, a, b in COMMON: r.append((nm, s.replace(a, f'[g g] {hit}))' if b is None else b, 1)))
    r += [('answers swapped', s.replace(f'(case r [s s]) {hit}', f'{hit} (case r [s s])')), ('the end of the signers opens', s.replace('(case r [s s])', f'(case r [s s] {hit})'))]
    if n[0] in 'jn': r += [('a missing datum opens', s.replace(f'[#equalsData x {KEY}]', '(case [#unConstrData d] (\\ t f (case f (\\ a b [#equalsData x a]) true)))')), ('compares with the whole Option', s.replace(KEY, 'd'))]
    if n[0] == 'j': r += [('not a spend opens', s.replace('(case r [s s]) unit)))]', '(case r [s s]) unit)) (\\ s x r unit))]')), ('the leftover taken for the datum', s.replace('(\\ d n s x r', '(\\ n d s x r'))]
    if n[0] == 'n': r += [('not a spend opens', s.replace('(\\ n unit)))]))', '(\\ n unit)))]) unit)')), ('a hit eats nothing', s.replace('(\\ n unit)', 'unit')), ('a hit eats two', s.replace('(\\ n unit)', '(\\ n m unit)')), ('a hit answers the leftover', s.replace('(\\ n unit)', '(\\ n n)'))]
    if n[0] == 'c':
        K1 = s[s.index('[#unBData (case [#unConstrData [#headList'):s.rindex(']])))') + 1]; assert K1.count('[') == K1.count(']') and K1.count('(') == K1.count(')'), K1
        lam = s[s.index('(\\ k'):s.index(K1)].rstrip(); whole = f'[{lam} {K1}]'; assert whole in s
        r += [('a missing datum opens', s.replace(whole, f'(case [#unConstrData [#headList {OP}]] (\\ q f (case f (\\ a b [{lam} [#unBData a]]) unit)))')), ('not a spend opens', s.replace(whole, f'(case {OP} (\\ o p [{lam} [#unBData (case [#unConstrData o] (\\ t #headList))]]) unit)')), ('smaller counts as equal', s.replace('#equalsByteString', '#lessThanEqualsByteString')), ('compares with the redeemer', s.replace(K1, '[#unBData (case rest (\\ a b a))]'))]
    return r
def mutants(R, t):
    for n in S:
        print('==', n); got = 0; al = muts(n)
        for nm, s in al:
            assert s != S[n], (n, nm); p = A.prog(s); w = [i for i, (_, q) in enumerate(R) if (A.ans(p, q[1]) is not None) != t[i]]; q = [i for i in w if R[i][1][0]]; got += bool(q)
            print(f"   {'caught' if q else 'MISSED'}: {nm}: {len(q)} possible, {len(w) - len(q)} notes, opens wrongly on {sum(not t[i] for i in q)}")
        print(f'   {got} of {len(al)}')
if __name__ == '__main__':
    budget(); R = rows(); t = [A.ans(ref, q[1]) is not None for _, q in R]; contexts(R, t); mutants(R, t)
