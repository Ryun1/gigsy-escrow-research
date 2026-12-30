"""show.py FILE.hex: decode to the lab notation, builtins with their forces folded in."""
import sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "lab")); import cost, uplc
def go(t, env):
    k = t[0]; f = 0; u = t
    while u[0] == "force": f += 1; u = u[1]
    if u[0] == "builtin":
        d = f - uplc.FORCES.get(u[1], 0); s = "#" + u[1]
        for _ in range(d): s = f"(! {s})"
        return s if d >= 0 else f"{s}<{d}>"
    if k == "var": return env[-1 - t[1]]
    if k == "lam":
        ns = []; e = list(env)
        while t[0] == "lam": n = f"v{len(e)}"; ns.append(n); e.append(n); t = t[1]
        return f"(\\ {' '.join(ns)} {go(t, e)})"
    if k == "app":
        a = []
        while t[0] == "app": a.append(t[2]); t = t[1]
        return "[" + " ".join([go(t, env)] + [go(x, env) for x in reversed(a)]) + "]"
    if k == "force": return f"(! {go(t[1], env)})"
    if k == "delay": return f"(~ {go(t[1], env)})"
    if k == "case": return "(case " + " ".join(go(x, env) for x in [t[1], *t[2]]) + ")"
    if k == "constr": return f"(constr {t[1]} " + " ".join(go(x, env) for x in t[2]) + ")"
    if k == "error": return "error"
    ty, v = t[1], t[2]
    return str(v) if ty == "int" else "$" if ty == "bytes" and not v else "unit" if ty == "unit" else str(v).lower() if ty == "bool" else f"<{ty} {v}>"
if __name__ == "__main__":
    for p in sys.argv[1:]: print(go(cost.load(p), []))
