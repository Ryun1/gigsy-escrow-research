"""Exact combos with the reader bound late, as in zero-best."""
from lib import *; import gen
for a in ["LKSV","LKSN","LKFV","LKFN","LASV","LASN","LAFV","LAFN","LOSV","LOSN","LOFV"]:
    s=gen.src(*a,"X",0).replace(" ada [#lookupCoin $ $])\n",")\n")
    b=s.index("funded ["); 
    s1=s.replace("(let (datum","(let (ada [#lookupCoin $ $] datum")
    s2=s.replace("(case more (\\ purpose nil","(let (ada [#lookupCoin $ $]) (case more (\\ purpose nil")+")"
    for i,x in enumerate((s1,s2)):
        p=price(x); print(a,i,p[0][0],p[0][1],"B",p[0][2],"exec",p[0][0]-44*p[0][1],p[1],p[2],flush=True); (H/f"{'UNSAFE-' if p[1] or p[2] else ''}z-{a}{i}.src").write_text(x+"\n")
