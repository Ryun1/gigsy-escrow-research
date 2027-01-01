"""Every order within SLACK bits of the least for a helper set, priced: python near.py SLACK SECONDS SETS.."""
import sys; import orders6 as o, time
P = o.P; CTX = P.scored("escrow")
for h in sys.argv[3:]:
    H = frozenset(h.split("+")); t = time.time(); low, out, seen = o.orders(H, int(sys.argv[1]), against=None, secs=float(sys.argv[2])); r = {}
    for b, body in out: s = o.program(body, H); r[s] = P.price(s, CTX)
    v = sorted((x[2], x[0], x[1], s) for s, x in r.items() if x); best = {}
    for p, b, run, s in sorted(v, key=lambda x: x[2]): best.setdefault(b, round(run, 1))
    print(h, "least", low, "programs", len(r), "run", len(v), f"{time.time() - t:.0f}s", "bits: least run", sorted(best.items()), "best", round(v[0][0], 2) if v else None, flush=True)
    if v: open(f"d6-{h}.src", "w").write(v[0][3] + "\n")
