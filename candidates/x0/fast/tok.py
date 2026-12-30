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
    if k in ("force", "builtin"):                      # the evaluator has no forces of its own: only a builtin with exactly its own forces is safe to pass on
        n = 0
        while t[0] == "force": t = t[1]; n += 1
        if t[0] != "builtin": raise ValueError("force on something that isn't a builtin")
        if n != uplc.FORCES.get(t[1], 0): raise ValueError(f"{t[1]} with {n} forces")
        return ["b", t[1]]
    if k == "delay": raise ValueError("delay")
    if k == "error": return ["e"]
    if k == "case": return ["c", str(len(t[2])), *tok(t[1], d), *[x for b in t[2] for x in tok(b, d)]]
    if k == "constr": return ["s", str(t[1]), str(len(t[2])), *[x for b in t[2] for x in tok(b, d)]]
    return {"int": lambda: ["ki", str(t[2])], "unit": lambda: ["ku"], "bool": lambda: ["kt" if t[2] else "kf"], "data": lambda: ["kd", t[2].lower()], "bytes": lambda: ["ky"]}[t[1]]()
if __name__ == "__main__":
    for f in sys.argv[1:]: print(" ".join(tok(uplc.parse(Path(f).read_text()))))
