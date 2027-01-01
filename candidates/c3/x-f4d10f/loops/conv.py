# conv.py FILE.src OUT.src: rewrites [(\ s [s s L]) (\ s l (case l (\ x (case T [s s] (\ _ unit)))))] into the branch-function loop
import sys; sys.path.insert(0, "lab"); import uplc as U
def show(x):
    if isinstance(x, str): return x
    return "[" + " ".join(map(show, x[1:])) + "]" if x[0] == "APP" else "(" + " ".join(map(show, x)) + ")"
n = [0]
def go(x):
    if isinstance(x, str): return x
    x = [go(a) for a in x]
    try:
        _, o, f = x; assert x[0] == "APP" and o[0] == "\\" and len(o) == 3 and len(f) == 4; s = o[1]; assert o[2][:3] == ["APP", s, s] and len(o[2]) == 4
        L = o[2][3]; s2, l, c = f[1:]; assert c[0] == "case" and c[1] == l and len(c) == 3; _, x1, b = c[2]
        assert b[0] == "case" and len(b) == 4 and b[2] == ["APP", s2, s2] and b[3][0] == "\\" and b[3][2] == "unit"; T = b[1]
    except (AssertionError, ValueError, IndexError, TypeError): return x
    n[0] += 1; r = f"r{n[0]}"
    return ["APP", ["\\", s, ["case", L, ["APP", s, s]]], ["\\", s2, x1, r, ["case", T, ["case", r, ["APP", s2, s2]], "unit"]]]
src = open(sys.argv[1]).read(); t = go(U.read(U.tokens(src))); open(sys.argv[2], "w").write(show(t) + "\n"); print(n[0], "loops,", U.bits(U.parse(src)), "->", U.bits(U.parse(show(t))), "bits")
