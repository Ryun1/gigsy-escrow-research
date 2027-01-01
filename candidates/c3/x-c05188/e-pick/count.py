import sys; sys.argv += ["room=40"]
src = open("solve.py").read().split("base1 =")[0]; exec(src); n = [len(opts[k]) for k in names]; print(sum(n), "options,", sum(a * b for i, a in enumerate(n) for b in n[i+1:]), "pairs,", round(T1 - T0, 1), "s", {k: len(opts[k]) for k in names})
