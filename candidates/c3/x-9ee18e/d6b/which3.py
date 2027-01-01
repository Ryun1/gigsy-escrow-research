"""Which quick-check cases a program gets wrong, with where the case came from."""
import json, sys; sys.path.insert(0, "/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions")
import price as P, engine, uplc
d = json.load(open(P.R / "lab/c3/work/escrow.json"))
print({k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in d.items()}); print({k: str(v)[:80] for k, v in d["rows"][0].items()})
f = engine.comp(uplc.parse(open(sys.argv[1]).read()))
n = 0
for i, r in enumerate(d["rows"]):
    ok = all(engine.run(f, engine.uncbor(bytes.fromhex(c))) is not None for c in r["runs"])
    if ok != bool(r["want"]) :
        n += 1; print(i, {k: (str(v)[:600]) for k, v in r.items() if k != "runs"})
        if n < 4: print("  ", engine.uncbor(bytes.fromhex(r["runs"][0])).v[1][2:] if hasattr(engine.uncbor(bytes.fromhex(r["runs"][0])), "v") else "")
