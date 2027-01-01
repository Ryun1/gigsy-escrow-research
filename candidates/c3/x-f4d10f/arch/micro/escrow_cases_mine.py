#!/usr/bin/env python3
"""escrow_cases.py: the escrow is Round 2's contract, and the judge's own transactions let through programs we proved wrong there. This adds to lab/c3/work/escrow.cases
the Round 2 transactions that catch every known wrong program, and 4,000 more at random. Run it again whenever escrow.cases is made afresh."""
import json, random, subprocess, sys
from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); C = R / "candidates/c3/x-f4d10f/arch/micro/cases/escrow.cases"; B = R / "lab/c3/refill/target/release/refill"; random.seed(5)
def load(f): ls = Path(f).read_text().splitlines(); n, g, s = [*map(int, ls[0].split()), 0][:3]; return ls[1:1 + n], ls[1 + n:1 + n + g], s
nodes, groups, scored = load(C); at = {}; out = []; tg = []
def bring(ns, gs):
    m = {}
    def go(i):
        if i in m: return m[i]
        w = ns[i].split(" "); k = w[0]
        if k in "CLM": w = [k, *([w[1]] if k == "C" else []), *[str(go(int(x))) for x in w[1 + (k == "C"):] if x]]
        key = " ".join(w); j = at.get(key)
        if j is None: j = at[key] = len(out); out.append(key)
        m[i] = j; return j
    for g in gs: w = g.split(); tg.append(" ".join([w[0], *[str(go(int(x))) for x in w[1:]]]))
sys.setrecursionlimit(100000); bring(nodes, groups)
bad = sys.argv[1] if len(sys.argv) > 1 else str(R / "candidates/c3/escrow/known-wrong.tok")
for f in ("cases.txt", "cases2.txt"):
    f = R / "candidates/x0/fast" / f; ns, gs, _ = load(f); t = f.read_text().split("\n", 1); tmp = Path(__import__("tempfile").mkdtemp(dir="/tmp")) / f.name; tmp.write_text(t[0] + (" 2\n" if len(t[0].split()) == 2 else "\n") + t[1])
    o = subprocess.run(["nice", B, tmp, bad, "--cover"], capture_output=True, text=True); assert o.returncode == 0, o.stderr[-500:]
    ks = [int(l) for l in o.stdout.split("\n") if l and l[0] != "-"]; print(f.name, len(ks), "catch the wrong ones;", o.stdout.count("- "), "programs nothing catches")
    bring(ns, [gs[i] for i in sorted({*ks, *random.sample(range(len(gs)), 2000)})])
C.write_text(f"{len(out)} {len(tg)} {scored}\n" + "\n".join(out) + "\n" + "\n".join(tg) + "\n"); print(len(groups), "to", len(tg), "transactions")
