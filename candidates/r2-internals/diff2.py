"""Lab against Scalus on value-builtin costs and edge cases."""
import sys, diff
from diff import *
I, B, M = ctx.I, ctx.B, ctx.M
T = uplc.parse("(\\ x (case [#lessThanEqualsInteger -9 [#lookupCoin $ $ [#unValueData x]]] true unit))"); P = {}
for np in (1, 2, 3, 4, 7, 8, 15):
    for nt in (1, 2, 3, 4, 9):
        P[f"v{np}x{nt}"] = (T, M((B(b""), M((B(b""), I(5)))), *[(B(bytes([p + 1]) * 28), M(*[(B(bytes([t])), I(t + 1)) for t in range(nt)])) for p in range(np)]))
P["key33"] = (T, M((B(b""), M((B(b""), I(5)))), (B(b"\1" * 33), M((B(b""), I(5)))))); P["huge"] = (T, M((B(b""), M((B(b""), I(2**127)))))); P["max"] = (T, M((B(b""), M((B(b""), I(2**127 - 1))))))
run(P)
