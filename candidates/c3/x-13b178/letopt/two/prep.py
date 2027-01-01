"""o3.tsv and the older list -> two/all.tok, cheapest first, each program once"""
import sys; from pathlib import Path
R = Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path[:0] = [str(R / "lab"), str(R / "lab/c3")]
import uplc; uplc.ARITY["sha2_256"] = 1; sys.setrecursionlimit(9999); from cases import tok
D = R / "candidates/c3/x-13b178/letopt"; rows = [l.rstrip("\n").split("\t") for l in open(R / "candidates/c3/coord-f46f26/repair/two/o3.tsv")]
out, seen = [], set()
for r in sorted(rows, key=lambda r: float(r[0])):
    t = tok(uplc.parse(r[-1]))
    if t not in seen: seen.add(t); out.append(t)
n = len(out)
for t in open(D / "lib/two-of-three.tok").read().splitlines():
    if t not in seen: seen.add(t); out.append(t)
(D / "two/all.tok").write_text("".join(t + "\n" for t in out)); print(n, "from o3,", len(out) - n, "older")
