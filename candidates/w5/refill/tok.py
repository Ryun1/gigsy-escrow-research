"""tok.py FILE.src..: prefix tokens (variables as levels) for the Rust refiller, one program a line"""
import sys
from pathlib import Path
R0 = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(R0 / "lab")]
import uplc
def tok(t, d=0):
    k = t[0]
    if k == "var": return ["v", str(d - 1 - t[1])]
    if k == "lam": return ["l", *tok(t[1], d + 1)]
    if k == "app": return ["a", *tok(t[1], d), *tok(t[2], d)]
    if k == "force":
        n, u = 1, t[1]
        while u[0] == "force": n, u = n + 1, u[1]
        return ["b", u[1]] if u[0] == "builtin" and n == uplc.FORCES.get(u[1], 0) else ["f", *tok(t[1], d)]
    if k == "delay": return ["d", *tok(t[1], d)]
    if k == "builtin": return ["r" if uplc.FORCES.get(t[1], 0) else "b", t[1]]
    if k == "error": return ["e"]
    if k == "case": return ["c", str(len(t[2])), *tok(t[1], d), *[x for b in t[2] for x in tok(b, d)]]
    if k == "constr": return ["s", str(t[1]), str(len(t[2])), *[x for b in t[2] for x in tok(b, d)]]
    return {"int": lambda: ["ki", str(t[2])], "unit": lambda: ["ku"], "bool": lambda: ["kt" if t[2] else "kf"], "data": lambda: ["kd", t[2].lower()], "bytes": lambda: ["ky"]}[t[1]]()
if __name__ == "__main__":
    for f in sys.argv[1:]: print(" ".join(tok(uplc.parse(Path(f).read_text()))))
