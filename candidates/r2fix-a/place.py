"""place.py FILE..: move the coin reader's definition (value) to every enclosing node, under every order of the other bindings; keep the cheapest."""
import itertools, os, sys; from pathlib import Path
sys.argv.insert(1, os.environ.get("V", "a")); sys.path.insert(0, str(Path(__file__).parent)); import check
from order import out, uses
uplc, cost = check.uplc, check.cost
def spots(x, n):
    """x with n's definition wrapped round each node that still contains every use"""
    yield lambda d, x=x: ["let", [n, d], x]
    if isinstance(x, str): return
    k = [i for i, y in enumerate(x) if i and uses(y, n)]
    if len(k) == 1 and not (x[0] == "\\" and k[0] != len(x) - 1):
        for f in spots(x[k[0]], n): yield lambda d, f=f, i=k[0]: x[:i] + [f(d)] + x[i + 1:]
for p in sys.argv[2:]:
    x = uplc.read(uplc.tokens(Path(p).read_text())); b = dict(zip(x[1][0::2], x[1][1::2])); d = b.pop("value"); res = []
    for q in itertools.permutations(b.items()):
        if any(uses(e, m) for i, (_, e) in enumerate(q) for m, _ in q[i:]): continue
        for f in spots(["let", [y for z in q for y in z], x[2]] if False else x[2], "value"):
            s = out(["let", [y for z in q for y in z], f(d)])
            try: res.append((uplc.bits(uplc.parse(s)), s))
            except Exception as e: pass
    res = {s: k for k, s in res}; best = min(res.values()); c = sorted((cost.score(uplc.parse(s))["award"], k, s) for s, k in res.items() if k <= best + 6)[0]
    print(Path(p).name, len(res), "layouts, fewest bits", best, "-> cheapest", c[0], c[1], "bits"); Path(p).with_suffix(".place.src").write_text(c[2] + "\n")
