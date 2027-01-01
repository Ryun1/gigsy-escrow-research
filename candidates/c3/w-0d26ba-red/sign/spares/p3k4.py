"""time-lock p3 and two-of-three k4: contexts on scalus, budget, mutants."""
import sys, json, itertools, subprocess, tempfile, os
from pathlib import Path
which = sys.argv[1:]; sys.argv = ['x']; K = Path(__file__).resolve().parent; sys.path[:0] = [str(K.parent), str(K.parent / 'k5')]
import attack as A, engine
from attack import B, I, L, C, ctx, spend, cbor, some, num, rng, ZERO, FULL, KEYS, T
import attack5 as T3
sys.stdout.reconfigure(line_buffering=True); engine.LIMIT[0] = 60_000 * 100 * engine.MEM
LASTF = '(\\ q f (case f (\\ a b (case b (\\ e u b) f))))'
def longer():
    for o in (KEYS[0], KEYS[4]):
        for n in (40, 122):
            for p in (0, 1, n // 2, n):
                s = sorted({num(o, -1 - j) for j in range(p)} | {num(o, 1 + j) for j in range(n - p)})
                for lo in (T - 1, T, T + 1, None):
                    for hi in (None, T + 9): d = C(0, B(o), I(T)); yield 1, ctx(spend(d), I(0), sorted(s + [o]), rng(lo, hi), d); yield 1, ctx(spend(d), I(0), s, rng(lo, hi), d)
        d = C(0, B(o), I(T)); b = ctx(spend(d), I(0), [o], rng(T, None), d).v[1]           # leftovers no ledger builds, since p3 hands every tail on
        for i in (C(1, b[2].v[1][0], some(d), d), C(1, b[2].v[1][0], C(0, d, I(1))), C(1, b[2].v[1][0], C(1, I(0), d)), C(0, some(d)), C(2, I(0), I(0), some(d)), C(3, I(0), I(0), I(0), some(d)), C(1), C(0)): yield 0, C(0, b[0], b[1], i)
SRC = {n: (A.C3 / f).read_text() for n, f in (('p3', 'time-lock/w-0d26ba/p3.src'), ('k4', 'two-of-three/w2-0d26ba/k4.src'))}; NAME = {'p3': 'time-lock', 'k4': 'two-of-three'}
def rows(n):
    seen = {}
    for g in ((A.timelock(), longer()) if n == 'p3' else (A.twothree(), ((ok, c) for ok, _, _, c in T3.everyone()))):
        for ok, c in g: q = seen.setdefault(cbor(c), [int(ok), c]); q[0] = q[0] or int(ok)
    return list(seen.items())
def muts(n):
    s = SRC[n]; r = lambda a, b: s.replace(a, b, 1)
    if n == 'p3':
        CMP = '(case [#lessThanInteger [#unIData (case [#unConstrData kind] (\\ _ #headList))] [#unIData [#headList q]]] #headList)'; assert CMP in s
        return [('start must be later than opens', r('#lessThanInteger', '#lessThanEqualsInteger')), ('time not checked', r(CMP, '#headList')), ('comparison the other way round', r(CMP, CMP.replace('[#lessThanInteger [#unIData (case [#unConstrData kind] (\\ _ #headList))] [#unIData [#headList q]]]', '[#lessThanInteger [#unIData [#headList q]] [#unIData (case [#unConstrData kind] (\\ _ #headList))]]'))),
            ('the end instead of the start', r('(\\ kind _ _ (case [#lessThanInteger [#unIData (case [#unConstrData kind] (\\ _ #headList))]', '(\\ kind _ up (case [#lessThanInteger [#unIData (case [#unConstrData (case [#unConstrData [#headList up]] (\\ _ #headList))] (\\ _ #headList))]')),
            ('no start counts as long ago', r(CMP, f'(case [#unConstrData kind] (\\ u f (case f (\\ a b (case [#lessThanInteger [#unIData a] [#unIData [#headList q]]] #headList)) #headList)))')), ('only the first signer counts', r('(case r [s s])', 'error')), ('the end of the signers opens', r('(case r [s s])', '(case r [s s] unit)')),
            ('nobody signing opens', r('[s s])) (\\ s x r', '[s s] unit)) (\\ s x r')), ('answers swapped', r('(case r [s s]) unit', 'unit (case r [s s])')), ('the redeemer read as the info', r('(case r (\\ _ #headList))])', '(case r (\\ a b a))])')), ('records opened without looking at their tag', r('#dropList) k)', '(\\ a b b)) k)')), ('opens is not read from the datum but 0', r('[#unIData [#headList q]]', '0'))]
    OPN = '(case [#unConstrData (case r (\\ _ #headList))] #dropList)'; assert OPN in s; E = '[(case m z) (~ error)]'; assert E in s; KS = f'(case [#unConstrData [#headList {OPN}]] (\\ _ #headList))'; assert KS in s
    G2 = f'[(case [(case [#unListData {KS}] g) g] g) g]'; assert G2 in s
    return [('one key is enough', r(G2, f'[(case [#unListData {KS}] g) g]')), ('no miss allowed', r(E, 'error')), ('a second miss allowed (z = g again)', r(E, '[(case m z) z]')), ('the last key may miss', r(E, '[(case m z (\\ q m)) (~ error)]')), ('a hit gives the signers left, not the keys', r('(~ error)]) m)', '(~ error)]) n)')), ('no signers counts as a hit', r('(case [#unListData s] [h h])', '(case [#unListData s] [h h] m)')),
        ('only the first signer counts', r('(case n [h h] ' + E + ')', E)), ('smaller counts as equal', r('#equalsByteString', '#lessThanEqualsByteString')), ('answers swapped', r('(case n [h h] ' + E + ') m', 'm (case n [h h] ' + E + ')')), ('the redeemer read as the info', r('(case r (\\ _ #headList))', '(case r (\\ a b a))')), ('first field, whatever the purpose', r(OPN, OPN.replace('#dropList)', '(\\ a b b))'))), ('last field, whatever the purpose', r(OPN, OPN.replace('#dropList)', LASTF + ')'))),
        ('not a spend opens', r(f'[(\\ _ unit) {G2}]', f'(case {OPN} (\\ o p [(\\ _ unit) {G2.replace("[#headList " + OPN + "]", "o")}]) unit)'))]
def ok(x): return x is not None and x != 'endless'
def go(p, c):
    try: return engine.run(p.f, c)
    except engine.Over: return 'endless'
for n in which:
    ref = engine.Program(A.C3 / NAME[n] / 'ours.hex'); p = A.prog(SRC[n]); R = rows(n); t = [go(ref, q[1]) for _, q in R]; o = [go(p, q[1]) for _, q in R]
    hx = A.tohex.tohex(SRC[n]); hf = {'p3': A.C3 / 'time-lock/w-0d26ba/p3.hex', 'k4': A.C3 / 'two-of-three/w2-0d26ba/k4.hex'}[n]; print(f'== {n}: {len(hx) // 2} bytes, .hex the same: {hf.exists() and hf.read_text().strip() == hx}')
    f = Path(tempfile.mkdtemp()) / 'x'; f.write_text(json.dumps([ref.hex, hx]) + '\n' + '\n'.join(b.hex() for b, _ in R) + '\n')
    V = [json.loads(l) for l in subprocess.run(['node', str(A.H / 'sc.mjs'), str(f)], capture_output=True, text=True, check=True).stdout.split('\n') if l]; assert len(V) == len(R)
    d = [i for i, v in enumerate(V) if v[0][0] != v[1][0]]; bad = sum((v[j][0] == 1) != ok(x) or ok(x) and list(engine.units(x)) != v[j][1:] for v, a, b in zip(V, t, o) for j, x in ((0, a), (1, b)))
    print(f'   {len(R)} contexts, all on scalus, {sum(q[0] for _, q in R)} possible, {sum(v[0][0] for v, r in zip(V, R) if r[1][0])} of them opened by theirs. HOLES {sum(R[i][1][0] for i in d)}, notes {sum(1 - R[i][1][0] for i in d)}. engine against scalus {bad} different. endless {o.count("endless")}. opened and ours dearer in mem {sum(v[0][0] and v[1][0] and v[1][1] > v[0][1] for v in V)}, cpu {sum(v[0][0] and v[1][0] and v[1][2] > v[0][2] for v in V)}')
    k = {}
    for (_, q), v in zip(R, V):
        if q[0]: i = q[1].v[1][2].v; z = k.setdefault('mint spend withdraw certificate vote proposal'.split()[i[0]] + (' without a datum' if i[0] == 1 and i[1][1].v[0] else ''), [0, 0, 0]); z[0] += 1; z[1] += v[0][0]; z[2] += v[1][0]
    print('   possible [contexts, theirs opens, ours opens]:', k)
    for i in sorted(d, key=lambda i: -R[i][1][0])[:5]: print('     differs, possible' if R[i][1][0] else '     note', 'theirs', V[i][0][0], 'ours', V[i][1][0], str(R[i][1][1].v[1][2])[:200])
    if n == 'p3':
        g = lambda p, k, a=0: engine.units(go(p, (lambda d: ctx(spend(d), I(0), [num(ZERO, 1000 + j) for j in range(k)] + [num(ZERO, 5000)] + [num(ZERO, 6000 + j) for j in range(a)], rng(T, None), d))(C(0, B(num(ZERO, 5000)), I(T))))); X = []
        for q in (ref, p): a, b = g(q, 0), g(q, 1); s = tuple(y - x for x, y in zip(a, b)); assert all(g(q, z, w) == tuple(x + z * y for x, y in zip(a, s)) for z in (2, 60, 123, 200) for w in (0, 40)); X.append((a, s))
        print('   theirs one lock, a stranger:', X[0], 'ours:', X[1], 'dearer from (mem, cpu):', [next((k for k in range(2000) if X[1][0][u] + k * X[1][1][u] > X[0][0][u] + k * X[0][1][u]), None) for u in (0, 1)])
        rw = []
        for nm, dt, red, sg, rg in A.configs('time-lock'): c = ctx(spend(dt), red, sg, rg, dt); rw.append(('', nm, *engine.units(go(ref, c)), *engine.units(go(p, c))))
        A.safe('time-lock alone', rw)
    else: T3.SRC = SRC['k4']; T3.cost()
    al = muts(n); got = 0; engine.LIMIT[0] = 20_000 * 100 * engine.MEM; Z = list(range(0, len(R), 1 if n == 'p3' else 2 + 1))
    for nm, s in al:
        assert s != SRC[n], nm; m = A.prog(s); w = [i for i in Z if ok(go(m, R[i][1][1])) != ok(t[i])]; q = [i for i in w if R[i][1][0]]; got += bool(q)
        print(f"   {'caught' if q else 'MISSED'}: {nm}: {len(q)} possible, {len(w) - len(q)} notes, opens wrongly on {sum(not ok(t[i]) for i in q)}")
    print(f'   {got} of {len(al)}, on {len(Z)} contexts')
