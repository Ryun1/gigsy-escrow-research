"""inline.py FILE.src: the program with every named function (redex or bound helper) written out at each use, closed lambdas only, not self-applied ones; beta-reduced."""
import sys; sys.path.insert(0, "/Users/xxxx/auto-research/gigsy-escrow-research/lab")
import uplc; uplc.ARITY["sha2_256"] = 1
def sh(t, d, c=0):
    k = t[0]
    if k == "var": return ("var", t[1] + d if t[1] >= c else t[1], "x")
    if k == "lam": return ("lam", sh(t[1], d, c + 1), t[2])
    if k == "app": return ("app", sh(t[1], d, c), sh(t[2], d, c))
    if k in ("force", "delay"): return (k, sh(t[1], d, c))
    if k in ("case",): return (k, sh(t[1], d, c), [sh(b, d, c) for b in t[2]])
    if k == "constr": return (k, t[1], [sh(b, d, c) for b in t[2]])
    return t
def su(t, a, i=0):
    k = t[0]
    if k == "var": return sh(a, i) if t[1] == i else ("var", t[1] - (t[1] > i), "x")
    if k == "lam": return ("lam", su(t[1], a, i + 1), t[2])
    if k == "app": return ("app", su(t[1], a, i), su(t[2], a, i))
    if k in ("force", "delay"): return (k, su(t[1], a, i))
    if k == "case": return (k, su(t[1], a, i), [su(b, a, i) for b in t[2]])
    if k == "constr": return (k, t[1], [su(b, a, i) for b in t[2]])
    return t
def cnt(t, i=0):
    k = t[0]
    if k == "var": return int(t[1] == i)
    if k == "lam": return cnt(t[1], i + 1)
    if k == "app": return cnt(t[1], i) + cnt(t[2], i)
    if k in ("force", "delay"): return cnt(t[1], i)
    if k == "case": return cnt(t[1], i) + sum(cnt(b, i) for b in t[2])
    if k == "constr": return sum(cnt(b, i) for b in t[2])
    return 0
def selfy(b, i=0):   # is variable i of b applied to itself
    k = b[0]
    if k == "app" and b[1][0] == "var" and b[1][1] == i and b[2][0] == "var" and b[2][1] == i: return True
    if k == "lam": return selfy(b[1], i + 1)
    if k == "app": return selfy(b[1], i) or selfy(b[2], i)
    if k in ("force", "delay"): return selfy(b[1], i)
    if k == "case": return selfy(b[1], i) or any(selfy(x, i) for x in b[2])
    return False
def red(t):
    k = t[0]
    if k == "lam": return ("lam", red(t[1]), t[2])
    if k == "app":
        f, a = red(t[1]), red(t[2])
        if f[0] == "lam" and not selfy(f[1]) and (a[0] in ("var", "lam") and not (a[0] == "lam" and selfy(a[1])) or cnt(f[1]) == 1 and a[0] != "app" and a[0] != "case"): return red(su(f[1], a))
        return ("app", f, a)
    if k in ("force", "delay"): return (k, red(t[1]))
    if k == "case": return (k, red(t[1]), [red(b) for b in t[2]])
    if k == "constr": return (k, t[1], [red(b) for b in t[2]])
    return t
def src(t, d=0):
    k = t[0]
    if k == "var": return f"v{d - 1 - t[1]}"
    if k == "lam": return f"(\\ v{d} {src(t[1], d + 1)})"
    if k == "app": return f"[{src(t[1], d)} {src(t[2], d)}]"
    if k == "force":
        u = t; m = 0
        while u[0] == "force": u = u[1]; m += 1
        if u[0] == "builtin": return "#" + u[1]
        return f"(! {src(t[1], d)})"
    if k == "delay": return f"(~ {src(t[1], d)})"
    if k == "builtin": return "#" + t[1]
    if k == "case": return "(case " + " ".join(src(x, d) for x in [t[1], *t[2]]) + ")"
    if k == "constr": return f"(constr {t[1]} " + " ".join(src(x, d) for x in t[2]) + ")"
    if k == "error": return "error"
    ty, v = t[1], t[2]
    return {"int": str(v), "unit": "unit", "bool": str(v).lower(), "nil": "nil", "data": f"(data {v})"}.get(ty) or ("$" if not v else f"(bytes {v.hex()})")
if __name__ == "__main__":
    t = red(uplc.parse(open(sys.argv[1]).read())); print(src(t)); print("; bits", uplc.bits(t, 24), file=sys.stderr)
