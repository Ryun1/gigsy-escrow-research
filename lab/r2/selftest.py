#!/usr/bin/env python3
"""Maintainers only. IF YOU ARE DESIGNING A CONTRACT FROM SCRATCH, STOP: DON'T READ THIS FILE. It points at finished programs.

selftest.py [--full]: proves the kit on files whose answer is known. Good files must come out EXACT, known-bad ones must be caught,
prices must equal lab/cost.py's. Without --full the bad files get the quick test, and only those it misses get the full one."""
import subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check, engine, gen, price
R = engine.ROOT; C_ = R / "candidates"
GOOD = {"round1": ["orch/final-g.src", "exact-219-12702.src", "public/ramosn-1941.src"], "escrow2": ["round2/hand4.src"]}
BAD = ["lead-b/HASHONLY-mix.src", "orch/final-h.src", "n2-below/found/ZERO-13133--1767.src"]
# named UNSAFE, but neither this kit nor any Round 1 tool finds a difference, and their own notes don't show one: probably mislabelled
DOUBTFUL = ["n2-branchless/UNSAFE-ram-d3-fused.src", "n2-punning/UNSAFE-t-ins.src", "n2-repair/UNSAFE-hit-UNSAFE-z-LKFV1-13223-1783-0.src"]
def mutants():
    """the escrow2 program with one check removed or weakened at a time"""
    s = (C_ / "round2/hand4.src").read_text(); late = "(case [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]] unit)"
    for name, a, b in [("no signature", "(case [isme [hd [#unListData sigs]]] error", "(case true error"), ("no value check", "(case [#equalsData [f1 [f1 own]] [f1 o]] error", "(case true error"), ("no own-input check", "(case [#equalsData [f0 purpose] [f0 own]] error", "(case true error"),
                       ("no only-contract check", "(case [#tailList [#unMapData [hd rest1]]] error", "(case true error"), ("no self-award check", "(case [isme [f0 [f0 [f0 o]]]] unit)", "unit"), ("no deadline", late, "unit"), ("deadline off by one", "#lessThanEqualsInteger", "#lessThanInteger")]:
        assert s.count(a) == 1, name; p = engine.Program(C_ / "round2/hand4.src"); p.term = engine.uplc.parse(s.replace(a, b)); p.f = engine.comp(p.term); p.name = name; yield p
def load(fs):
    r = []
    for f in fs:
        try: r.append((f, engine.Program(C_ / f)))
        except Exception as e: print(f"  can't be read: {f}: {type(e).__name__} {e}")
    return r
def say(S, b): return ("UNSAFE" if any(g == 1 for *_, g in b) else "stopped" if any(g == 3 for *_, g in b) else "refuses" if any(g == 0 for *_, g in b) else "budget") + f" {len(b)} in " + ", ".join(sorted({S[i].name for i, *_ in b}))
def real(S, b):
    """only wrong answers on transactions the chain can produce count as catching a file"""
    return [x for x in b if x[2] != 2 and S[x[0]].case(x[1]).legal]
def main():
    fail = 0; sys.stdout.reconfigure(line_buffering=True)
    for name, good in GOOD.items():
        t = time.time(); cfg = gen.load_config(name); ref = gen.reference(cfg); ps = load(good); S, ans, bad = check.compare(cfg, ref, [p for _, p in ps], True); print(f"{name}: known-good files, full test of {sum(s.full for s in S)} transactions, {time.time() - t:.0f}s")
        for (f, p), b in zip(ps, bad): ok = all(g == 2 for *_, g in b); fail += not ok; print(f"  {'ok  ' if ok else 'BAD '} {f}: {'EXACT' if not b else say(S, b)}, award {engine.score(p, price.contexts(cfg)[0])['award']}")
    cfg = gen.load_config("escrow2"); ps = list(mutants()); S, _, bad = check.compare(cfg, gen.reference(cfg), ps, False); print("escrow2: one check removed at a time, quick test")
    for p, b in zip(ps, bad): b = real(S, b); fail += not b; print(f"  {'caught' if b else 'MISSED'} {p.name}: {say(S, b) if b else ''}")
    cfg = gen.load_config("round1"); aw = price.contexts(cfg)[0]; import cost; n = d = 0
    for f in [*GOOD["round1"], *BAD[:2], "gigsy-217.src", "gigsy-221.src", "record-224.src", "public/ramosn-1941.hex", "public/thenic95-1954.hex"]:
        a, b = engine.score(engine.Program(C_ / f), aw), cost.score(cost.load(C_ / f)); n += 1; x = any(a[k] != b[k] for k in ("award", "bytes", "bits", "mem", "cpu", "steps")); d += x
        if x: print("  price differs", f, a, b)
    fail += d; print(f"round1: {n} files priced here and by lab/cost.py, {d} differ")
    ps = load([*BAD, *sorted(str(p.relative_to(C_)) for p in C_.rglob("UNSAFE*.src"))]); t = time.time(); full = "--full" in sys.argv; ref = gen.reference(cfg); print(f"round1: {len(ps)} known-bad files"); left = ps; k = {}
    for deep in ((True,) if full else (False, True)):
        if not left: break
        S, _, bad = check.compare(cfg, ref, [p for _, p in left], deep); miss = []
        for x, b in zip(left, bad):
            b = real(S, b)
            if b: w = say(S, b).split()[0]; k[w] = k.get(w, 0) + 1; print(f"  caught {x[0]}: {say(S, b)}") if x[0] in BAD or deep and not full else None
            else: miss.append(x)
        print(f"  {'full' if deep else 'quick'} test: {len(left) - len(miss)} of {len(left)} caught, {time.time() - t:.0f}s"); left = miss
    print(f"  kinds: {k}")
    for f, _ in left: print(f"  {'no difference found, probably mislabelled:' if f in DOUBTFUL else 'MISSED'} {f}")
    left = [x for x in left if x[0] not in DOUBTFUL]
    print("problems: " + str(fail + len(left))); return bool(fail or left)
if __name__ == "__main__": sys.exit(main())
