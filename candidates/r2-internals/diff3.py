"""Record on ledger-shaped fuzz contexts: lab verdict and cost against Scalus."""
import random
from diff import *
import fuzz
t = cost.load(ROOT / "candidates/gigsy-217.src"); h = uplc.encode(t); uplc.encode = lambda _: h
R = random.Random(77); P = {}
while len(P) < 6000:
    for c in fuzz.gen(R): P[f"f{len(P)}"] = (t, c)
print("lab says ok:", sum(fuzz.ok(t, c) for _, c in P.values())); run(P)
