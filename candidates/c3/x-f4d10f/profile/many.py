"""many.py NAME FILE..: prices only, one process, cheapest first (scored transactions only: says nothing about right or wrong)"""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent)); from prof import *
c = scored(sys.argv[1]); o = []
for f in sys.argv[2:]:
    try: s = engine.score(engine.Program(f), c); s and o.append((s["award"], s["bits"], f))
    except Exception: pass
for x in sorted(o)[:12]: print(*x)
