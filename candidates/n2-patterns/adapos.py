"""adapos.py FILE..: try the lookupCoin let at every place around its uses; write the smallest to p-FILE."""
import sys; sys.path.insert(0,"beam")
from rw import *
def opt(root):
    W=list(walk(root)); p0=next(p for p,t,_ in W if islet(t) and t[2][0]=="a" and t[2][1][0]=="a" and t[2][1][1]==("b","lookupCoin"))
    L=get(root,p0); x,e=L[1][1],L[2]; r=put(root,p0,L[1][2]); us=[p for p,t,_ in walk(r) if t==("v",x)]; l=lca(us)
    c=[]
    for n in range(len(l)+1):
        p=l[:n]; u=put(r,p,let(x,e,get(r,p))); rt=runtime(comp(u))
        if rt: c.append((award(bitsof(u),rt),bitsof(u),rt,n,u))
    return min(c,key=lambda c:c[:3]),min(c,key=lambda c:(c[1],c[2]))
if __name__=="__main__":
    for f in sys.argv[1:]:
        a,b=opt(uniq(named(cost.load(f)))); print(f,[round(z,1) for z in a[:4]],"smallest",[round(z,1) for z in b[:4]]); open("p-"+Path(f).name,"w").write(show(b[4])+"\n")
