"""owner/batch-gap/3307c: contexts on scalus, mutants, and where its batches fail against 3,307's. Uses spares.py."""
import re, sys, json, subprocess, tempfile, hashlib
from pathlib import Path
sys.argv = ['x']; import spares as Q; from spares import A, B, I, engine, num, ZERO, ctx, spend, cbor, OP, LASTF
F = A.C3 / 'owner/batch-gap'; raw = (F / '3307c.src').read_text(); hx = (F / '3307c.hex').read_text(); ren = dict(v1='c', v2='tx', v3='rest', v4='g', v5='t', v7='x', v8='r', v6='s', v9='t', v10='t')
src = re.sub(r'\bv\d+\b', lambda m: ren[m[0]], raw); assert A.tohex.tohex(src) == A.tohex.tohex(raw)
print('source and .hex are the same bytes:', A.tohex.tohex(raw) == hx.strip(), len(hx.strip()) // 2, '| sha256 of the hex text without newline', hashlib.sha256(hx.strip().encode()).hexdigest(), '| of the file as it is', hashlib.sha256(hx.encode()).hexdigest(), '| of the bytes', hashlib.sha256(bytes.fromhex(hx.strip())).hexdigest())
E3 = f'[#equalsData x (case [#unConstrData [#headList {OP}]] (\\ t #headList))]'; SG = '[#unListData [#headList (case [#unConstrData tx] (\\ t [#dropList 8]))]]'; assert E3 in src and SG in src
def muts(n):
    s = src; r = lambda a, b: s.replace(a, b, 1)
    return [('only the first signer counts', r('[(case r s) s]', 'error')), ('nobody signing opens', r(f'[(case {SG} g) g]', f'[(case {SG} g (\\ q unit)) g]')), ('the end of the signers opens', r('(case r s)', '(case r s (\\ q unit))')), ('the first signer is skipped', r(SG, f'[#tailList {SG}]')),
        ('answers swapped', r('[(case r s) s] unit', 'unit [(case r s) s]')), ('the redeemer read as the info', r('(case rest (\\ t #headList))', '(case rest (\\ a b a))')), ('first field, whatever the purpose', r(OP, OP.replace('#dropList', '(\\ a b b)'))), ('last field, whatever the purpose', r(OP, OP.replace('#dropList', LASTF))),
        ('a missing datum opens', r(E3, f'(case [#unConstrData [#headList {OP}]] (\\ t f (case f (\\ a b [#equalsData x a]) true)))')), ('not a spend opens', r(E3, f'(case {OP} (\\ o p [#equalsData x (case [#unConstrData o] (\\ t #headList))]) true)')), ('compares with the whole Option', r(E3, f'[#equalsData x [#headList {OP}]]')), ('compares with the redeemer', r(E3, '[#equalsData x (case rest (\\ a b a))]'))]
Q.S.clear(); Q.S['3307c'] = src; Q.muts = muts
Q.budget(); R = Q.rows(); t = [A.ans(Q.ref, q[1]) is not None for _, q in R]; Q.contexts(R, t); Q.mutants(R, t)
# batches: sizes as in w-0d26ba-orch/batch.py
M, U = A.CM, A.CU; h = lambda n: 1 if n < 24 else 2 if n < 256 else 3
size = lambda L, N, mem: 1 + 1 + (1 + h(L) + 36 * L) + 2 + 6 + 38 + (1 + h(N) + 30 * N) + 35 + 1 + (1 + h(N) + 101 * N) + (1 + h(L) + sum(4 + (1 if i < 24 else 2 if i < 256 else 3) + (3 if mem < 65536 else 5) + 5 for i in range(L))) + 2
def line(p):
    f = lambda k: engine.units(A.ans(p, ctx(spend(B(num(ZERO, 5000))), I(0), [num(ZERO, 1000 + j) for j in range(k)] + [num(ZERO, 5000)], dat=B(num(ZERO, 5000)))))
    a, b = f(0), f(1); s = tuple(y - x for x, y in zip(a, b)); assert f(120) == tuple(x + 120 * y for x, y in zip(a, s)); return a, s
ta, ts = line(Q.ref); print('== batches')
fail = {}
for n, p in (('3307', A.prog((F / '3307.src').read_text())), ('3307c', A.prog(src))):
    a, s = line(p); bad = []
    for L in range(1, 340):
        for N in range(1, 125):
            if size(L, N, ta[0] + (N - 1) * ts[0]) > 16384: break
            top = min(L * (N - 1), (M - L * ta[0]) // ts[0], (U - L * ta[1]) // ts[1])
            if top < 0: break
            if L * a[0] + top * s[0] > M or L * a[1] + top * s[1] > U: bad.append((L, N, top, size(L, N, ta[0] + (N - 1) * ts[0]), L * a[0] + top * s[0], L * a[1] + top * s[1]))
    fail[n] = bad; one = [x + 122 * y for x, y in zip(a, s)]
    print(f'{n}: one lock {a}, a stranger {s}; {len(bad)} pairs of locks and signers can fail. (locks, signers, strangers before the owners in all, bytes, our mem, our cpu): fewest locks {min(bad)}, fewest signers {min(bad, key=lambda b: (b[1], b[0]))}, smallest {min(bad, key=lambda b: b[3])}; most locks {max(bad)[0]}')
    print(f'   one lock, 123 signers, the owner last: {one}, {one[0] / M:.1%} of mem and {one[1] / U:.1%} of cpu; locks with the owner last of 123 that fit: {min(M // one[0], U // one[1])}')
print('   the same pairs fail for both:', {b[:2] for b in fail['3307']} == {b[:2] for b in fail['3307c']})
L, N, top = min(fail['3307c'])[:3]; s = [num(ZERO, 1000 + j) for j in range(N)]; pos = [N - 1] * (top // (N - 1)); pos += [top - sum(pos)] if len(pos) < L else []; pos += [0] * (L - len(pos)); assert sum(pos) == top and len(pos) == L
f = Path(tempfile.mkdtemp()) / 'x'; f.write_text(json.dumps([Q.ref.hex, A.tohex.tohex((F / '3307.src').read_text()), hx.strip()]) + '\n' + '\n'.join(cbor(ctx(spend(B(s[p])), I(0), s, dat=B(s[p]))).hex() for p in pos) + '\n')
V = [json.loads(l) for l in subprocess.run(['node', str(A.H / 'sc.mjs'), str(f)], capture_output=True, text=True, check=True).stdout.split('\n') if l]
for i, n in enumerate(('theirs', '3307', '3307c')): m, c = sum(v[i][1] for v in V), sum(v[i][2] for v in V); print(f'   the failing batch with fewest locks on scalus, {L} locks, {N} signers: {n} each lock opens {all(v[i][0] for v in V)}, mem {m}, cpu {c}, {"fits" if m <= M and c <= U else "DOES NOT FIT"}')
