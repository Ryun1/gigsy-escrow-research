"""order.py FILE..: try every legal order of the outer let bindings (it moves the byte padding of the empty strings); rewrite the file as the cheapest."""
import itertools, os, sys; from pathlib import Path
if __name__ == "__main__": sys.argv.insert(1, os.environ.get("V", "a"))
sys.path.insert(0, str(Path(__file__).parent)); import check
uplc, cost = check.uplc, check.cost
def out(x):
    if isinstance(x, str): return x
    return "[" + " ".join(map(out, x[1:])) + "]" if x and x[0] == "APP" else "(" + " ".join(map(out, x)) + ")"
def uses(x, n): return x == n if isinstance(x, str) else any(uses(y, n) for y in x)
for p in sys.argv[2:] if __name__ == "__main__" else []:
    x = uplc.read(uplc.tokens(Path(p).read_text())); assert x[0] == "let", p; b = list(zip(x[1][0::2], x[1][1::2])); best = None
    for q in itertools.permutations(b):
        if any(uses(e, m) for i, (_, e) in enumerate(q) for m, _ in q[i:]): continue
        s = out(["let", [y for z in q for y in z], x[2]]); k = uplc.bits(uplc.parse(s))
        if best is None or k < best[0]: best = (k, s)
    s0 = cost.score(uplc.parse(best[1])); print(Path(p).name, "from", uplc.bits(cost.load(p)), "to", best[0], "bits, award", s0["award"], s0["bytes"], "bytes,", 8 * (s0["bytes"] - 2) - best[0], "spare"); Path(p).write_text(best[1] + "\n")
