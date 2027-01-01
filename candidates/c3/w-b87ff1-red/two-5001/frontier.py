"""Where the known gap really starts: locks x signers that fit 16,384 bytes, fit theirs' budget and not ours. Same datum in every lock. Then the smallest ones as whole transactions (all inputs, redeemers) on scalus. Also: best-5116 on every context."""
import sys, importlib.util, itertools, collections
sys.dont_write_bytecode = True
from pathlib import Path
sp = importlib.util.spec_from_file_location('red', Path(__file__).with_name('attack.py')); X = importlib.util.module_from_spec(sp); sp.loader.exec_module(X); A = X.A
CM, CU = A.CM, A.CU; h = lambda n: 1 if n < 24 else 2 if n < 256 else 3
def size(L, N, mem):                                                          # batch.py's
    body = 1+(1+h(L)+36*L)+(1+1)+(1+5)+(1+1+36)+(1+h(N)+30*N)+(1+34); wits = 1+(1+h(N)+101*N)+(1+h(L)+sum(1+1+(1 if i<24 else 2 if i<256 else 3)+1+1+(3 if mem<65536 else 5)+5 for i in range(L))); return 1+body+wits+2
al = [A.num(A.ZERO, 1000 + j) for j in range(130)]; pts = []
def cost(p, d, s): r = X.ans(p, X.ctx(X.spend(d), X.I(0), s, dat=d)); return X.engine.units(r)
for N in range(2, 125):
    best = None
    for i, j in {(N-2, N-1), (0, N-1), (0, 1), (N//2, N-1)}:
        if i >= j: continue
        for t in (A.FULL, A.ZERO):
            for q in itertools.permutations((al[i], al[j], t)):
                d = X.L(map(X.B, q)); x, y = cost(X.REF, d, al[:N]), cost(X.OURS, d, al[:N]); l = min(CM // y[0], CU // y[1]) + 1
                if l * x[0] <= CM and l * x[1] <= CU and size(l, N, x[0]) <= 16384 and (best is None or l < best[0]): best = (l, N, size(l, N, x[0]), l*x[0], l*x[1], l*y[0], l*y[1], q)
    if best: pts.append(best)
few, small = min(pts, key=lambda b: (b[0], b[1])), min(pts, key=lambda b: b[2]); lown = min(pts, key=lambda b: b[1])
print('sizes with a gap, signers', pts[0][1], 'to', pts[-1][1])
for nm, b in (('fewest locks', few), ('fewest signers', lown), ('smallest', small)):
    l, N, by, *u, q = b; d = X.L(map(X.B, q)); ins = X.L([X.C(0, A.ref(i), A.out(A.adr(X.C(1, X.B(A.SELF))), 2_000_000, X.C(2, d))) for i in range(l)]); rd = X.M([(X.C(1, A.ref(i)), X.I(0)) for i in range(l)])
    cs = [X.cbor(X.ctx(X.C(1, A.ref(i), X.some(d)), X.I(0), al[:N], dat=d, f0=ins, f9=rd)).hex() for i in range(l)]; S = X.scal([X.REF.hex, (X.H / 't.hex').read_text().strip()], cs)
    print(nm, l, 'locks', N, 'signers', by, 'bytes; theirs mem, cpu', u[:2], 'ours', u[2:], '| scalus whole transaction', all(s[0][0] and s[1][0] for s in S), [sum(s[k][m] for s in S) for k in (0, 1) for m in (1, 2)], 'datum places', [al.index(x) if x in al else ('last' if x == A.FULL else 'first') for x in q])
p = X.prog((A.C3 / 'two-of-three/best-5116.src').read_text()); T = collections.Counter()
for b, k in X.rows():
    c = X.uncbor(b); r = [X.ans(q, c) is not None for q in (X.REF, p, X.OURS)]
    if len(set(r)) > 1: T[k, *r] += 1
print('class, theirs, 5116, 5001 open:', dict(T))
