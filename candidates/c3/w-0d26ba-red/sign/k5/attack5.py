"""two-of-three best-5089. attack5.py answers | loop | cost | mutants     (../attack.py has the context builders)
A run stopped by engine.py after 12,000 steps (20,000 in the first runs) counts as refused; a sample of those runs on scalus to the full budget."""
import sys, json, itertools, random, subprocess, tempfile, time
from pathlib import Path
what = sys.argv[1:]; sys.argv = ['attack.py', 'none']; K = Path(__file__).resolve().parent; sys.path.insert(0, str(K.parent)); import attack as A
import engine
from attack import B, I, L, C, ctx, spend, cbor, ZERO, FULL, KEYS, num
import os, uplc
SRC = (A.C3 / 'two-of-three/best-5089.src').read_text(); SAME = None
if os.environ.get('P') == '5087':                       # m5087 is this text with one change: checked on the encoded bytes, which hold no names
    old = SRC; SRC = SRC.replace('(case [#unConstrData c] #dropList)', '(case [#unConstrData c] (\\ a b b))'); M5 = (A.C3 / 'two-of-three/w-b87ff1/m5087.src').read_text()
    assert A.tohex.tohex(SRC) == A.tohex.tohex(M5) != A.tohex.tohex(old); print('m5087 is 5089 with the context opened by (\\ a b b) in place of dropList and nothing else: the same bytes')
ref = engine.Program(A.C3 / 'two-of-three/ours.hex'); rnd = random.Random(5)
def go(p, c):
    """cost, None (fails) or 'endless'"""
    try: return engine.run(p.f, c)
    except engine.Over: return 'endless'
engine.LIMIT[0] = 12_000 * 100 * engine.MEM      # a run that ends takes 12,000 steps at most here (asserted in answers)
op = lambda r: r is not None and r != 'endless'
def scalus(progs, cs):
    f = Path(tempfile.mkdtemp()) / 'x'; f.write_text(json.dumps(progs) + '\n' + '\n'.join(cbor(c).hex() for c in cs) + '\n')
    return [json.loads(l) for l in subprocess.run(['node', str(A.H / 'sc.mjs'), str(f)], capture_output=True, text=True, check=True).stdout.split('\n') if l]
def crowd(srt, gaps):
    """strangers in the four gaps round the sorted keys, at random places in each"""
    e = [-1] + [int.from_bytes(k, 'big') for k in srt] + [1 << 224]; r = []
    for i, g in enumerate(gaps): r += [x.to_bytes(28, 'big') for x in {rnd.randrange(e[i] + 1, e[i + 1]) for _ in range(g)}] if e[i + 1] - e[i] > 1 else []
    return r
GAPS = [(0, 0, 0, 0), *[tuple(n if j == i else 0 for j in range(4)) for i in range(4) for n in (1, 2, 120)], (1, 1, 1, 1), (2, 0, 3, 1), (0, 7, 0, 7), (30, 30, 30, 30), (0, 60, 60, 0), (60, 0, 0, 60)]
def everyone():
    """every order, every subset, strangers in every gap"""
    for srt in (sorted(KEYS[:3]), [ZERO, KEYS[1], FULL], [KEYS[0], num(KEYS[0], 1), num(KEYS[0], 2)]):
        for g in GAPS:
            cr = crowd(srt, g)
            for n in range(8):
                s = sorted(cr + [x for i, x in enumerate(srt) if n >> i & 1])
                for p in itertools.permutations(srt): yield 1, p, s, ctx(spend(L(map(B, p))), I(0), s, dat=L(map(B, p)))
def rows():
    seen = {}
    for ok, p, s, c in everyone(): seen.setdefault(cbor(c), [ok, c, p, s])
    for ok, c in A.twothree():
        k = cbor(c); q = seen.setdefault(k, [int(ok), c, None, None]); q[0] = q[0] or int(ok)
    return list(seen.values())
def answers():
    p = A.prog(SRC); R = rows(); t = [go(ref, r[1]) for r in R]; o = [go(p, r[1]) for r in R]; hx = [ref.hex, A.tohex.tohex(SRC)]
    fin = [i for i in range(len(R)) if o[i] != 'endless']; end = [i for i in range(len(R)) if o[i] == 'endless']
    S = scalus(hx, [R[i][1] for i in fin]); eng = sum((s[j][0] == 1) != op(x) or op(x) and list(engine.units(x)) != s[j][1:] for i, s in zip(fin, S) for j, x in ((0, t[i]), (1, o[i])))
    d = [i for i in range(len(R)) if op(t[i]) != op(o[i])]
    top = max(x >> 60 for x in t + o if op(x)) // 100; assert top < 12_000 and 'endless' not in t; print('longest run that opens:', top, 'steps')
    print(f'{len(R)} contexts, {sum(r[0] for r in R)} possible, {sum(op(x) for x, r in zip(t, R) if r[0])} opened by theirs. HOLES {sum(R[i][0] for i in d)}, notes {sum(1 - R[i][0] for i in d)}. Endless {len(end)}, of which theirs opens {sum(op(t[i]) for i in end)}. scalus against engine on the {len(fin)} that end: {eng} different')
    for i in sorted(d, key=lambda i: -R[i][0])[:8]: print('  ', 'HOLE' if R[i][0] else 'note', 'theirs', op(t[i]), 'ours', o[i] if o[i] == 'endless' else op(o[i]), str(R[i][1].v[1][2])[:200], 'signers', str(R[i][1].v[1][0].v[1][8])[:160])
    # endless exactly when the datum's first two keys are both missing and somebody signs
    w = [r for r, x in zip(R, o) if r[2] and (x == 'endless') != (bool(r[3]) and r[2][0] not in r[3] and r[2][1] not in r[3])]; print('   endless when the first two of the datum are missing and there is a signer, otherwise never: exceptions', len(w))
    print('   endless runs that are not a spend:', sum(R[i][1].v[1][2].v[0] != 1 for i in end), '| not possible:', sum(1 - R[i][0] for i in end))
    dear = [i for i in fin if op(t[i]) and any(a > b for a, b in zip(engine.units(o[i]) if op(o[i]) else (0, 0), engine.units(t[i])))]; print('   opened, ours dearer than theirs in mem or cpu:', len(dear))
    smp = rnd.sample(end, 25); t0 = time.time(); S = scalus(hx, [R[i][1] for i in smp]); print(f'   25 endless ones on scalus: opened {sum(s[1][0] for s in S)}, theirs {sum(s[0][0] for s in S)}; budget used {min(s[1][1] for s in S)}..{max(s[1][1] for s in S)} mem, {min(s[1][2] for s in S)}..{max(s[1][2] for s in S)} cpu; {(time.time() - t0) / 25:.2f} s each')
def allend():
    """every endless run on scalus, to the whole budget"""
    p = A.prog(SRC); R = [r for r in rows() if go(p, r[1]) == 'endless']; t0 = time.time(); S = scalus([ref.hex, A.tohex.tohex(SRC)], [r[1] for r in R])
    print(f'   {len(R)} endless runs on scalus: opened by ours {sum(s[1][0] for s in S)}, by theirs {sum(s[0][0] for s in S)}; ours used at least {min(s[1][1] for s in S)} mem; {time.time() - t0:.0f} s')
def purposes():
    """how each purpose fares, and whether any but a spend gets as far as a comparison"""
    names = []; old = engine.BI['equalsByteString']; engine.BI['equalsByteString'] = lambda a, b: (names.append(1), old(a, b))[1]; p = A.prog(SRC); engine.BI['equalsByteString'] = old; k = {}
    for ok, c, _, _ in rows():
        i = c.v[1][2].v; n = 'mint spend withdraw certificate vote proposal'.split()[i[0]] + (' without a datum' if i[0] == 1 and i[1][1].v[0] else '') + ('' if ok else ' (impossible)'); names.clear(); x = go(p, c); q = k.setdefault(n, [0, 0, 0, 0]); q[0] += 1; q[1] += op(go(ref, c)); q[2] += op(x); q[3] += bool(names)
    for n, q in sorted(k.items()): print('  ', n, 'contexts, theirs opens, ours opens, ours compares anything:', q)
def loop():
    """what the endless run compares, turn by turn, against the trace by hand; and with 50 times the budget"""
    names = {}; old = engine.BI['equalsByteString']; log = []
    def spy(a, b): r = old(a, b); log.append((names.get(a, 's'), names.get(b, 's'), r)); return r
    engine.BI['equalsByteString'] = spy; p = A.prog(SRC); engine.BI['equalsByteString'] = old
    lim = engine.LIMIT[0]
    for n in (1, 2, 7, 100):
        for third in (0, 1):
            k = KEYS[:3]; names.clear(); names.update({x: f'k{i + 1}' for i, x in enumerate(k)}); s = sorted(crowd(sorted(k), (0, 0, 0, n - third)) + k[2:] * third); log.clear(); engine.LIMIT[0] = lim * 250
            r = go(p, ctx(spend(L(map(B, k))), I(0), s)); engine.LIMIT[0] = lim
            tag = [names.get(x, 's') for x in s]; want = [('k1', y, False) for y in tag]; turn = 0
            while len(want) < len(log): want += [('k2', y, False) for y in tag] + [('k2', 'k3', False)] * turn + [('k1', 'k3', False)]; turn += 1
            print(f'   {n} signers, k3 {"signs" if third else "missing"}: {r} after 3,000,000 steps; {len(log)} comparisons, {turn} turns, true ones {sum(x[2] for x in log)}; as traced by hand: {want[:len(log)] == log}')
def cost():
    p = A.prog(SRC); tot = [0, 0]; srt = sorted(KEYS[:3]); f = lambda q, c: engine.units(go(q, c)); W = [[], []]
    for perm in itertools.permutations(srt):
        for n in (3, 5, 6, 7):
            d = L(map(B, perm)); on = [x for i, x in enumerate(srt) if n >> i & 1]; m = lambda g: ctx(spend(d), I(0), sorted(crowd(srt, g) + on), dat=d)
            z = [f(q, m((0,) * 4)) for q in (ref, p)]; sl = [[tuple(b - a for a, b in zip(z[j], f(q, m(tuple(int(i == h) for i in range(4)))))) for h in range(4)] for j, q in enumerate((ref, p))]
            for g in [(120, 0, 0, 0), (0, 120, 0, 0), (0, 0, 120, 0), (0, 0, 0, 120), (31, 17, 40, 9), (3, 90, 5, 11)]:
                for j, q in enumerate((ref, p)): assert f(q, m(g)) == tuple(z[j][u] + sum(g[h] * sl[j][h][u] for h in range(4)) for u in (0, 1)), 'not linear'
            for u in (0, 1):
                tot[u] += (z[1][u] > z[0][u]) + sum(sl[1][h][u] > sl[0][h][u] for h in range(4)); W[u] += [z[1][u] / z[0][u]] + [sl[1][h][u] / sl[0][h][u] for h in range(4) if sl[0][h][u]]; tot[u] += sum(sl[0][h][u] == 0 and sl[1][h][u] > 0 for h in range(4))
    print(f'   24 orders and subsets, linear in the strangers of each of the 4 gaps. Parts where ours is dearer: mem {tot[0]}, cpu {tot[1]}. Largest ours/theirs: mem {max(W[0]):.1%}, cpu {max(W[1]):.1%}')
MUT = [('one key is enough', '[(case [(case', '[(\\ q (\\ w q)) [(case'), ('no miss allowed', '(case m z)', 'error'), ('a hit gives the signers left, not the keys', 'h] m))', 'h] n))'), ('no signers counts as a hit', '(case [#unListData s] h)', '(case [#unListData s] h (\\ q m))'),
       ('the last key may miss', '(case m z)', '(case m z (\\ q m))'), ('only the first signer counts', '(case n h (case m z))', '(case m z)'), ('smaller counts as equal', '#equalsByteString', '#lessThanEqualsByteString'), ('last field of anything', '#dropList)]] (\\ _ #headList))]', '(\\ t f (case f (\\ a b (case b (\\ e q b) f)))))]] (\\ _ #headList))]'), ('the redeemer read as the info', '(case r (\\ _ #headList))', '(case r (\\ a b a))'), ('first field, whatever the purpose', '#headList))] #dropList)', '#headList))] (\\ a b b))'), ('answers swapped', '[(case n h (case m z)) h] m', 'm [(case n h (case m z)) h]')]
def mutants():
    engine.LIMIT[0] = 12_000 * 100 * engine.MEM; R = rows()[::5]; t = [op(go(ref, r[1])) for r in R]
    for nm, a, b in MUT:
        s = SRC.replace(a, b, 1); assert s != SRC, nm
        if nm == 'one key is enough': s = SRC.replace('[(case [(case', '[(case', 1).replace('(\\ _ #headList))]] g) g] g) g]', '(\\ _ #headList))]] g) g]', 1).replace(' g) g] g) g]]', ' g) g]]', 1)
        assert s != SRC, nm
        p = A.prog(s); w = [i for i, r in enumerate(R) if op(go(p, r[1])) != t[i]]; q = [i for i in w if R[i][0]]
        print(f"   mutant {'caught' if q else 'MISSED'}: {nm}: {len(q)} possible, {len(w) - len(q)} notes, opens wrongly on {sum(not t[i] for i in q)}")
if __name__ == '__main__':
    sys.stdout.reconfigure(line_buffering=True)
    for w in what: print('==', w); globals()[w]()
