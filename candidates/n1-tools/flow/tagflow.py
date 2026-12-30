"""Rewrite (\\ tag fields (case tag (case fields F) (case LE fields))) to (\\ tag (case tag (\\ f (case f F)) (case LE (\\ r r)))): 4 bits less, same steps."""
import sys, re; sys.path.insert(0, 'lab'); import uplc, cost
def sx(s):
    t = re.findall(r"[()\[\]]|[^\s()\[\]]+", s); p = 0
    def rd():
        nonlocal p
        x = t[p]; p += 1
        if x in "([":
            l = [x]
            while t[p] not in ")]": l.append(rd())
            p += 1; return l
        return x
    return rd()
def tx(x): return x if isinstance(x, str) else x[0] + " ".join(tx(y) for y in x[1:]) + (")" if x[0] == "(" else "]")
n = 0
def go(x):
    global n
    if isinstance(x, str): return x
    if len(x) == 5 and x[1] == "\\" and isinstance(x[4], list) and x[4][1:3] == ["case", x[2]] and len(x[4]) == 5:
        t, f, (_, _, _, A, R) = x[2], x[3], x[4]
        if isinstance(A, list) and A[1:3] == ["case", f] and isinstance(R, list) and R[1] == "case" and R[-1] == f:
            n += 1
            return ["(", "\\", t, ["(", "case", t, ["(", "\\", f, go(A)], ["(", *map(go, R[1:-1]), ["(", "\\", "qq", "qq"]]]]
    return [x[0], *map(go, x[1:])]
for p in sys.argv[1:]:
    n = 0; s = tx(go(sx(open(p).read()))); r = cost.score(uplc.parse(s)); o = "candidates/n1-tools/flow/tf-" + p.split("/")[-1]
    open(o, "w").write(s + "\n"); print(n, round(r['bytes']*44 + r['mem']*.0577 + r['cpu']*.0000721, 1), r['bytes'], r['bits'], round(r['steps'], 1), o)
