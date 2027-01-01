"""only.py slot:choice[,choice].. -- solve.py options: the solver with some parts held to the ways named"""
import sys, parts
i = sys.argv.index("--")
for a in sys.argv[1:i]: k, v = a.split("=", 1); parts.SLOTS[k] = v.split("/")
sys.argv = [sys.argv[0]] + sys.argv[i + 1:]
exec(compile(open(__file__.replace("only.py", "solve.py")).read(), "solve.py", "exec"))
