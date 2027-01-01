"""same.py FILE.src..: does each .src still compile to the .hex beside it?"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine
def bare(t):
    k=t[0]
    if k=="var": return (k,t[1])
    if k=="lam": return (k,bare(t[1]))
    if k in ("force","delay"): return (k,bare(t[1]))
    if k=="app": return (k,bare(t[1]),bare(t[2]))
    if k in ("constr","case"): return (k,t[1] if k=="constr" else bare(t[1]),*map(bare,t[2]))
    return repr(t)
for a in sys.argv[1:]:
    s=Path(a); h=s.with_suffix(".hex")
    if not h.exists(): continue
    try: ok=bare(engine.Program(str(s)).term)==bare(engine.Program(str(h)).term)
    except Exception as e: ok=f"{type(e).__name__} {e}"
    if ok is not True: print("DIFFERS",a,ok)
print("compared",sum(Path(a).with_suffix(".hex").exists() for a in sys.argv[1:]))
