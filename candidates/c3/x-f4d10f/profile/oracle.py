#!/usr/bin/env python3
"""oracle.py: what each contract would cost if a thing were free. Ranks every part of all eight (parts/NAME.src), then groups.  oracle.py > TABLE.md
A free thing still has to be named to be used (12 bits + a step = 73), so 'most to gain' is the part's cost less 73 where its result is used."""
import contextlib, io, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import prof
from prof import *
VALUE = "datum signers outputs inputs start-time paid-amount hash next-datum A-locked-value A-build-output".split()
rows = []; per = {}; print("# Where the money is\n\nMeasured on the best programs of 18:20 UTC, 30 December (parts/NAME.src).\n")
for n in NAMES:
    c = scored(n); t = read((H / "parts" / f"{n}.src").read_text())[0]; x, fx, _ = measure(t, c); m = len(c); eq = sum(lov(v) for f, v in BY.items() if f.startswith("equals")) / m; tot = uplc.size(t) * 44 + x.run + fx
    with contextlib.redirect_stdout(io.StringIO()): d = main(["parts", n])
    per[n] = dict(tot=tot, d=d, eq=eq, bi=0, var=[0, 0, 0], lam=[0, 0, 0], app=[0, 0, 0], case=[0, 0, 0], con=[0, 0, 0], builtin=[0, 0, 0])
    for y in walk(x):
        k = y.t[0]; b = lov(y.bi) / m; per[n]["bi"] += b
        if k == "force": k = "builtin"
        if k in per[n]: q = per[n][k]; q[0] += y.own; q[1] += y.n * SL / m; q[2] += 1
    for l, (b, r, s, dy) in d.items():
        if l[:5] == "fixed": continue
        cost = b * BIT + dy; rows.append((cost - (73 if l in VALUE else 0), n, l if l != "-" else "helpers' wiring", b, dy, tot - cost))
rows.sort(key=lambda r: -r[0])
print("## Every part, by the most there is to gain\n\n| # | contract | part | bits | run | most to gain | share of the price |\n|---|---|---|---|---|---|---|")
for i, (g, n, l, b, r, w) in enumerate(rows, 1): print(f"| {i} | {n} | {l} | {b} | {r:.0f} | {g:.0f} | {100 * g / per[n]['tot']:.0f}% |")
G = {"loops": ("loop", "helper-recursion", "loop-inputs", "loop-outputs", "loop-rest", "counting", "helper-search", "signer-search", "A-output-search"), "one redeemer": ("one-redeemer", "A-one-redeemer"), "reaching the context, datum and transaction": ("open-context", "datum", "open-tx", "helper-second-record", "helper-open", "helper-headList", "-", "R-time"),
     "reaching the lists": ("signers", "outputs", "inputs"), "opening items": ("open-output", "open-input"), "comparisons (with their cases)": ("compare", "time-compare", "address-compare", "amount-compare", "value-compare", "own-ref-compare", "datum-compare", "rest-address-compare", "is-one-of-three", "A-winner-is-key")}
print("\n## If a whole kind of work were free: the price left\n\n| | " + " | ".join(NAMES) + " | saved in all |\n|---|" + "---|" * 9)
print("| now | " + " | ".join(f"{per[n]['tot']:.0f}" for n in NAMES) + " | |")
def line(name, f): v = [f(n) for n in NAMES]; print(f"| {name} | " + " | ".join(f"{per[n]['tot'] - s:.0f}" for n, s in zip(NAMES, v)) + f" | {sum(v):.0f} |")
for g, ls in G.items(): line(g + " free", lambda n: sum(per[n]["d"][l][0] * BIT + per[n]["d"][l][3] for l in ls if l in per[n]["d"]))
line("loops take no steps (bits kept)", lambda n: sum(per[n]["d"][l][3] for l in G["loops"] if l in per[n]["d"]))
line("equality builtins cost nothing to run", lambda n: per[n]["eq"]); line("every builtin costs nothing to run", lambda n: per[n]["bi"])
for k, nm in (("var", "naming a variable"), ("lam", "lambdas"), ("app", "applications"), ("case", "cases"), ("builtin", "builtins' names"), ("con", "constants")): line(f"{nm} free (bits and steps)", lambda n: per[n][k][0] * BIT + per[n][k][1])
print("\nMentions of variables, lambdas, applications, cases, builtins: " + "; ".join(f"{n} {'/'.join(str(per[n][k][2]) for k in ('var', 'lam', 'app', 'case', 'builtin'))}" for n in NAMES))
