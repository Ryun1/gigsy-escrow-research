"""relax.py TOK OUT: the two-of-three cases without the good transactions that TOK refuses (written here, holes/ is only read)"""
import sys; sys.path.insert(0, "../../holes"); import facts
D = facts.Ds("two-of-three"); y = dict(z.split(":") for z in facts.verdict("two-of-three", sys.argv[1])[0]); keep = []; n = 0; let = 0
for i, g in enumerate(D.G):
    got = all(y.get(str(c)) == "1" for c in g[1:])
    if got == bool(g[0]): keep.append(i)
    elif g[0]: n += 1
    else: let += 1; keep.append(i)
open(sys.argv[2], "w").write("\n".join([f"{D.n} {len(keep)} {D.k}"] + D.raw[1:D.n + 1] + [D.raw[D.n + 1 + i] for i in keep]) + "\n"); print("dropped", n, "wrongly refused; wrongly let out", let)
