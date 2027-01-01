#!/usr/bin/env python3
"""m.py NAME FILE..: price, wrong answers, and where the bits are: nodes, binders, mentions, builtins (with forces), constants."""
import sys, json, subprocess
from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0] = [str(R/"lab/r2"), str(R/"lab"), str(R/"lab/c3")]
import uplc
def count(t, c, parent=None):
    k = t[0]
    def add(n, b): c[n][0] += 1; c[n][1] += b
    if k == "var": add("mention", 12)
    elif k == "lam": add("binder", 4); count(t[1], c)
    elif k == "app": add("app", 4); count(t[1], c); count(t[2], c)
    elif k == "case": add("case", 5 + len(t[2])); count(t[1], c); [count(b, c) for b in t[2]]
    elif k == "constr": add("constr", 5 + 8 + len(t[2])); [count(b, c) for b in t[2]]
    elif k in ("force", "delay"):
        u = t
        while u[0] == "force": u = u[1]
        add("bforce" if u[0] == "builtin" else "force/delay", 4); count(t[1], c)
    elif k == "builtin": add("builtin", 11)
    elif k == "error": add("error", 4)
    else: add("const", uplc.bits(t, 0))
L = sys.argv[1]
for f in sys.argv[2:]:
    t = uplc.parse(open(f).read()); from collections import OrderedDict
    c = {n: [0, 0] for n in ("binder", "mention", "app", "case", "constr", "builtin", "bforce", "force/delay", "const", "error")}
    count(t, c)
    subprocess.run([str(R/".venv/bin/python"), "lab/r2/tohex.py", f], cwd=R, check=True, stdout=subprocess.DEVNULL)
    p = subprocess.run([str(R/".venv/bin/python"), "lab/c3/c3.py", "price", f"lab/c3/work/{L}.json", f[:-4] + ".hex"], cwd=R, capture_output=True, text=True).stdout.strip()
    k = subprocess.run(["lab/c3/moves.sh", L, f, "--check"], cwd=R, capture_output=True, text=True); k = (k.stdout + k.stderr).strip().splitlines()
    print(p); print("   ", k[-1] if k else "?"); print("   ", "  ".join(f"{n} {a}={b}b" for n, (a, b) in c.items() if a), " total", uplc.bits(t, 0))
