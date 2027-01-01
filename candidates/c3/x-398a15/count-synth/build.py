"""build.py FORM 'TERM' [FILE.src]: a term printed by synth as a whole program; prices and tests it with moves.sh --check"""
import re, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[3]
J1 = r"(\ k x (case [#unConstrData x] (\ _ f (case f k))))"
def toks(s): return re.findall(r"[(){}\[\]]|[^\s(){}\[\]]+", s)
def rd(t):
    x = t.pop(0)
    if x in "([{":
        e = {"(": ")", "[": "]", "{": "}"}[x]; o = [x]
        while t[0] != e: o.append(rd(t))
        t.pop(0); return o
    return x
def out(x): return x if isinstance(x, str) else x[0] + " ".join(map(out, x[1:])) + {"(": ")", "[": "]", "{": "}"}[x[0]]
ends = []
def cut(x):
    if isinstance(x, str): return x
    if x[0] == "{": ends.append((x[2], cut(x[3]))); return x[1]
    return [cut(y) for y in x]
def uses(x): return x in ("W",) if isinstance(x, str) else any(map(uses, x))
def whole(form, term):
    ends.clear(); l = next(l for l in (H / "forms.txt").read_text().splitlines() if l.split(" | ")[0] == form).split(" | ")
    w = l[12]; t = cut(rd(toks(term))); k = "k"
    if ends: k, n = ends[0]; k = "k" if k == "unit" else k; w = re.sub(r"\] k\)\)\]", lambda m: "] " + out(n) + "))]", w)
    w = re.sub(r"(?<![\w])V(?![\w])", "of1", w); w = re.sub(r"(?<![\w#])v(?![\w])", "val", w) if "x" in l[4] else w
    if k != "k":   # the parameter k gets the name of what it holds at the end
        d = rd(toks(w)); w = re.sub(r"(?<![\w#])k(?![\w])", k, w)
    x = t; path = []                      # W is bound at the last place that has every use of it below
    while True:
        c = [i for i, y in enumerate(x) if uses(y)] if not isinstance(x, str) else []
        if len(c) != 1: break
        path.append((x, c[0])); x = x[c[0]]
    new = ["[", ["(", "\\", "W", x], rd(toks(w))]
    if path: p, i = path[-1]; p[i] = new
    else: t = new
    return f"[(\\ J {out(t)}) {J1}]"
if __name__ == "__main__":
    s = whole(sys.argv[1], sys.argv[2]); f = Path(sys.argv[3]) if len(sys.argv) > 3 else H / "tmp.src"; f.write_text(s + "\n"); print(s)
    print(subprocess.run(["bash", str(R / "lab/c3/moves.sh"), "counter", str(f.resolve()), "--check"], capture_output=True, text=True).stdout)
