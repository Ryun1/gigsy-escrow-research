"""price.py: every distinct program entered after 19:53: exact price by our engine, whether its text is one of ours or an earlier entry (alpha-equal, padding ignored)."""
import json,sys,glob
from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab"),str(R/"lab/c3")]
import engine,c3; from engine import uncbor
def key(t):
    k=t[0]
    if k=="var": return ("v",t[1])
    if k=="lam": return ("l",key(t[1]))
    if k in("app",): return ("a",key(t[1]),key(t[2]))
    if k in("force","delay"): return (k,key(t[1]))
    if k=="case": return ("c",key(t[1]),tuple(map(key,t[2])))
    if k=="constr": return ("k",t[1],tuple(map(key,t[2])))
    if k=="con": return ("con",str(t[1]),str(getattr(t[2],"key",t[2])))
    return tuple(map(str,t))
def text(f): 
    try: return hash(key(engine.Program(str(f)).term))
    except Exception as e: return None
N="secret owner time-lock two-of-three shop swap counter escrow".split(); out=[]
for n in N:
    d=json.loads((R/f"lab/c3/work/{n}.json").read_text()); score=[[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in d["rows"] if r["scored"]]
    known={}
    C=H.parents[1]
    for f in sorted(glob.glob(str(C/f"w-0d26ba-mine/subs/{n}/*.hex"))): known.setdefault(text(f),"earlier:"+Path(f).stem)
    for f in glob.glob(str(C/f"{n}/*.hex"))+glob.glob(str(C/f"{n}/batch-gap/*.hex"))+glob.glob(str(C/f"posts/*/*{n}.hex"))+glob.glob(str(C/f"spares/*{n}*/*.hex")): known.setdefault(text(f),"ours:"+str(Path(f).relative_to(C)))
    rows=[]
    for f in sorted(glob.glob(str(H/f"subs/{n}/*.hex"))):
        if "8250618041" in f: continue   # MASM swap: not a program (the bot refused it)
        t=text(f); p=engine.Program(f); s=engine.score(p,score); same=known.get(t,"NEW"); known.setdefault(t,Path(f).stem)
        raw=44*s["bytes"]+.0577*s["mem"]+.0000721*s["cpu"] if s else 0
        rows.append((raw,Path(f).stem,p.bits,p.size,round(s["steps"],1) if s else 0,same))
    for r in sorted(rows): out.append((n,)+r); print(n,f"{r[0]:.2f}",*r[1:],sep="\t")
(H/"prices.tsv").write_text("\n".join("\t".join(map(str,r)) for r in out))
