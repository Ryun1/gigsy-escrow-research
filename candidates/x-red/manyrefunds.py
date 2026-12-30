"""250 refunds signed by the poster and nine keys that sort first: over the chain's budget with the reference, within it with ours. `rob` can't say this (12 inputs)."""
import sys; sys.path[:0] = ["lab/r2", "lab", "candidates/x-red"]
import budget as X
for n, k in ((250, 8), (250, 9)):
    r = X.refunds(n, k).runs(); print(n, "refunds,", k, "other signers: reference", X.cost(X.F.ref, r), X.F.ref.answer(r), [(X.cost(p, r), p.answer(r)) for p in X.F.PS])
