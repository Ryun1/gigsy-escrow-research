"""tok.py FILE..: prefix tokens for the Rust search, one program a line"""
import sys
from pathlib import Path
R0=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R0/"lab"),str(R0/"candidates/auto")]
import core, cost
import re
F_M=1; core_names={}
def nm(x): return core_names.get(x,re.sub(r"\d+$","",x))+"_"+re.sub(r"\D","",x)[-6:]
def names(t,c=None):
    """core.named's numbering, with the source names kept (f0 -> fz, f1 -> fo: trailing digits are the counter's)"""
    c=c if c is not None else [0]; k=t[0]
    if k=="lam":
        c[0]+=1; n=f"{t[2].rstrip('0123456789_') or 'u'}{c[0]}"; core_names[n]={"f0":"fz","f1":"fo"}.get(t[2],re.sub(r"[\d_]+","",t[2]) or "u"); names(t[1],c)
    elif k=="app": names(t[1],c); names(t[2],c)
    elif k in("force","delay"): names(t[1],c)
    elif k=="case": names(t[1],c); [names(b,c) for b in t[2]]
    elif k=="constr": [names(b,c) for b in t[2]]
def tok(t):
    k=t[0]
    if k=="v": return ["v",nm(t[1])]
    if k=="l": return ["l",nm(t[1]),*tok(t[2])]
    if k=="a": return ["a",*tok(t[1]),*tok(t[2])]
    if k=="b": return ["b",t[1]]
    if k=="e": return ["e"]
    if k in ("f","z"): return [k,*tok(t[1])]
    if k=="c": return ["c",str(len(t[2])),*tok(t[1]),*[x for b in t[2] for x in tok(b)]]
    if k=="s": return ["s",str(t[1]),str(len(t[2])),*[x for b in t[2] for x in tok(b)]]
    ty,v=t[1],t[2]
    return {"int":lambda:["ki",str(v)],"bytes":lambda:["ky","x"+v.hex()],"unit":lambda:["ku"],"bool":lambda:["kt" if v else "kf"],"data":lambda:["kd"],"list":lambda:["kn"]}[ty]()
if __name__=="__main__":
  for p in sys.argv[1:]: u=cost.load(p); core_names.clear(); names(u); print(" ".join(tok(core.named(u))))
