from lib import *; import gen, itertools
for self,val,lock,fin,ret in itertools.product("XH","LC","KAO","SF","VN"):
    best=None
    for lov in ((0,1) if val=="L" else (0,)):
        n=f"{val}{lock}{fin}{ret}{self}{lov}"; s=gen.src(val,lock,fin,ret,self,lov)
        try: p=price(s)
        except Exception as e: print(n,type(e).__name__,e); continue
        if p[0] is None: print(n,"FAILS",p[1]); continue
        if best is None or p[0][0]<best[1][0][0]: best=(n,p,s)
    if best:
        n,p,s=best; (H/(("" if not p[1] and not p[2] else "UNSAFE-")+"m-"+n+".src")).write_text(s+"\n")
        print(n,p[0][0],p[0][1],"B",p[0][2],"bits exec",p[0][0]-44*p[0][1],"budget",12727-p[0][0],"holes",",".join(p[1]),"diffs",p[2],flush=True)
