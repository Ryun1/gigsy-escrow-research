import re
s=open("candidates/c3/secret/w-0d26ba/floor.py").read()
i=s.index("memo = {}; NO"); j=s.index("def best("); 
new='''memo = {}; CAP = 319 - 28
def add(F, c, b, t):
    if b > CAP or t is None: return
    for x in F:
        if x[0] <= c + 1e-9 and x[1] <= b: return
    F[:] = [x for x in F if not (c <= x[0] + 1e-9 and b <= x[1])]; F.append((c, b, t))
def best(G, S, v):
    """every (run cost, bits, term) nothing else beats on both"""
    G, S = plain(G, S, v); key = (G, S, v)
    if key in memo:
        if memo[key] is None: raise SystemExit(f'going round in circles at {key}')
        return memo[key]
    memo[key] = None; F = []
    if not S:
        if held(G, v): add(F, STEP, 12, v)
        if v in CONST: add(F, STEP, CONST[v], v)
        if v == "unit": add(F, STEP, 10, "unit")
    for n, f, run, args, res in B:
        k = len(args) - len(S)
        if res != v or k < 0 or args[k:] != S or any(a not in UP.get(v, ()) and a not in CONST for a in args) or v in CONST: continue
        acc = [((1 + f + k)*STEP + run, 11 + 4*f + 4*k, "#" + n)]
        for a in args[:k]: acc = [(c + x[0], b + x[1], t + " " + x[2]) for c, b, t in acc for x in best(G, (), a)]
        for c, b, t in acc: add(F, c, b, "[" + t + "]" if k else t)
    if S:
        for x in best(name(G, S[0]), S[1:], v): add(F, STEP + x[0], 4 + x[1], f"(\\\\ {S[0]} {x[2]})")
    for p in UP.get(v, ()):
        if past(G, p, v): continue
        X = best(G, (), p)
        if not X: continue
        if p in PARTS and len(S) < DEEP:
            for y in best(G, PARTS[p] + S, v):
                for x in X: add(F, STEP + x[0] + y[0], 6 + x[1] + y[1], f"(case {x[2]} {y[2]})")
        if p == "b":
            for y in best(G, S, "unit"):
                for x in X: add(F, STEP + x[0] + y[0], 11 + x[1] + y[1], f"(case {x[2]} error {y[2]})")
        if not S and not held(G, p):
            for y in best(name(G, p), S, v):
                for x in X: add(F, 2*STEP + x[0] + y[0], 8 + x[1] + y[1], f"[(\\\\ {p} {y[2]}) {x[2]}]")
    memo[key] = F; return F
if __name__ == "__main__":
    DEEP = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    fix = 3*STEP + r(100, 100) - 0.81
    for c, b, t in sorted(best((0, 0, 0, 0, frozenset()), (), "ok")): print(f"run {c + fix:.3f} bits {b + 28} total {1848 + c + fix:.3f} {t}")
    print(len(memo), "states")
'''
open("candidates/c3/x-f4d10f/tie/pareto.py","w").write(s[:i]+new)
