"""the two mutants of k4 that were missed, on every context instead of every third"""
import sys; sys.argv = ['x']; import p3k4 as X
from p3k4 import A, engine
ref = engine.Program(A.C3 / 'two-of-three/ours.hex'); R = X.rows('k4')
for nm, s in X.muts('k4'):
    if 'z = g' in nm or 'last field' in nm:
        p = A.prog(s); w = [q for _, q in R if X.ok(X.go(p, q[1])) != X.ok(X.go(ref, q[1]))]; print(nm, '|', len(R), 'contexts, differs on', sum(q[0] for q in w), 'possible and', sum(1 - q[0] for q in w), 'notes')
