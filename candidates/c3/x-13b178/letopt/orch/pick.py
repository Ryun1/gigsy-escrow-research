"""count-*.log -> orch/redo.tok: programs whose written-out form is wrong, cheapest first"""
import re
rows, n = [], 0
for f in ("escrow", "escrow-new", "escrow-new2"):
    toks = open(f"lib/{f}.tok").read().splitlines(); cur = []
    for l in open(f"orch/count-{f}.log"):
        if l.startswith("== "): cur.append([float(l.split()[2]), False])
        elif "right true;" in l and cur: cur[-1][1] = True
    assert len(cur) == len(toks), (f, len(cur), len(toks))
    bad = [(p, t) for (p, ok), t in zip(cur, toks) if not ok]; n += len(toks); rows += bad
    print(f, "wrong when written out:", len(bad), "of", len(toks))
rows = sorted(set(rows)); open("orch/redo.tok", "w").write("".join(t + "\n" for _, t in rows)); print("all:", len(rows), "of", n, "cheapest", [p for p, _ in rows[:5]])
