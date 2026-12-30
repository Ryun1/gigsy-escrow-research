"""hunt.py BEST: every 90 s, price new .src/.hex files from the working folders; stop at the first one under BEST that passes the kit's quick test."""
import glob, os, subprocess, sys, time
sys.path[:0] = ["lab/r2", "lab"]; import engine, gen, price
best = int(sys.argv[1]); cfg = gen.load_config("round2"); aw, rf = price.contexts(cfg); seen = {}; end = time.time() + 24 * 3600
while time.time() < end:
    fs = [f for d in ("w[0-9]*", "x[0-9]*", "y[0-9]*", "z[0-9]*", "r2-steps", "r2-bits", "r3-orch/multi") for e in ("src", "hex") for f in glob.glob(f"candidates/{d}/**/*.{e}", recursive=True)]
    good = []
    for f in fs:
        if "UNSAFE" in f or "/weak/" in f or "HASHONLY" in f or "/cases/" in f or "target" in f: continue
        try: m = os.stat(f).st_mtime
        except OSError: continue
        if seen.get(f) == m: continue
        seen[f] = m
        try: s = engine.score(engine.Program(f), aw)
        except BaseException as e:
            if isinstance(e, KeyboardInterrupt): raise
            continue
        if s and 9000 < s["award"] < best: good.append((s["award"], f))
    good.sort()
    for i in range(0, len(good), 20):          # every file is screened by the fast checker, then the kit decides
        part = [f for _, f in good[i:i + 20]]; o = subprocess.run(["candidates/x0/fast/fast.sh", *part], capture_output=True, text=True).stdout
        for a, f in good[i:i + 20]:
            if any(l.startswith("WRONG") and f in l for l in o.split("\n")): continue
            k = subprocess.run([".venv/bin/python", "lab/r2/check.py", "round2", f, "--show", "0"], capture_output=True, text=True).stdout
            if "| EXACT" in k and "BUDGET" not in k: print(a, f, "\n", k[:400], flush=True); sys.exit()
            print("not exact in the kit:", a, f, k[:80].strip(), flush=True)
    time.sleep(120)
