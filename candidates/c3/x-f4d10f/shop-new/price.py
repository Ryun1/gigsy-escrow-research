"""Exact price of each of mk2's 192 orders."""
import sys,json,os; sys.path[:0]=["lab/r2","lab","candidates/c3/x-f4d10f/shop-new"]
import engine,mk2; from engine import uncbor
S=[[uncbor(bytes.fromhex(c)) for c in r["runs"]] for r in json.load(open("lab/c3/work/shop.json"))["rows"] if r["scored"]]; out=[]
f=f"candidates/c3/x-f4d10f/shop-new/tmp-{os.getpid()}.src"
for k,s in mk2.progs():
    open(f,"w").write(s+"\n"); p=engine.Program(f); m=c=0; ok=True
    for tx in S:
        for v in tx:
            r=engine.run(p.f,v)
            if r is None: ok=False; break
            a,b=divmod(r,engine.MEM); m+=a; c+=b
    if ok: B=(p.bits+7+1)//8+2 if False else None; out.append((0.0577*m/len(S)+0.0000721*c/len(S),p.bits,p.spare if hasattr(p,'spare') else None,k,s))
os.unlink(f)
for x in out: pass
import math
def total(x): return x[0]+44*(math.ceil((x[1]+1)/8)+2)
out.sort(key=total)
for i,x in enumerate(out[:8]): print(f"{total(x):.3f}",x[1],x[3]); open(f"candidates/c3/x-f4d10f/shop-new/p{i}.src","w").write(x[4]+"\n")
