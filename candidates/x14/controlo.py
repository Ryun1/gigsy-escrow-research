"""controlo.py: the control for an opening helper (no recursion), from the plant alone; same rules as control.py except:
 helper = the let-bound term without recursion; uses are taken one at a time
 region = the use with its arguments, and the lambda round it if that binds what it opens
 kept   = parts beside the use of at least 19 bits, lambdas too
 list   = the branch after unConstrData: every name, [a b] and (case a b) over the names there; both parameter orders"""
import sys,itertools; import control as C
from control import tx,at,put,walk,size,scope,binary,uplc
def load(f):
    x=binary(uplc.read(uplc.tokens(open(f).read()))); b=x[1]
    hn=[n for n,e in zip(b[0::2],b[1::2]) if not any(isinstance(y,list) and y[0]=="APP" and y[1]==y[2] for _,y in walk(e))]; assert len(hn)==1
    return x,hn[0],b[b.index(hn[0])+1]
def free(x,bd=()):
    o=[]
    def go(y,b):
        if isinstance(y,str):
            if y not in b and y not in o and y[0]!="#" and y not in C.WORDS and not y.isdigit() and not C.re.fullmatch(r"[0-9a-f]{8,}",y): o.append(y)
        elif y[0]=="\\": go(y[-1],b+tuple(y[1:-1]))
        else:
            for z in y[1:]: go(z,b)
    go(x,bd); return o
def callers(x,h):
    o=[]
    for p,y in walk(x[2],(2,)):
        if y==h:
            q=p[:-2] if at(x,p[:-2])[0]=="APP" and p[-2]==1 else p[:-1]
            par=at(x,q[:-1])
            if par[0]=="\\" and len(par)==3 and at(x,q)[1][2]==par[1]: q=q[:-1]
            o.append(q)
    return o
def kept(x,q,h):
    r=at(x,q); base=q
    if r[0]=="\\": base=q+(2,)
    y=at(x,base); c=[(1,2),(2,)] if isinstance(y[1],list) else [(2,)]
    return [base+p for p in c if isinstance(at(x,base+p),list) and size(at(x,base+p))>=19]
def listing(d):
    ps=[]; y=d
    while y[0]=="\\": ps.append(y[1]); y=y[2]
    n=["t","fs"]+ps; bod=n+["[%s %s]"%p for p in itertools.product(n,n)]+["(case %s %s)"%p for p in itertools.product(n,n)]; o=[]
    # what is opened: the parameter under unConstrData
    s=y[1]; 
    for perm in itertools.permutations(ps):
        for b in bod: o.append("(\\ %s (case %s (\\ t fs %s)))"%(" ".join(perm),tx(s),b))
    return {"P%d"%i:t for i,t in enumerate(o)}
def jobs(f,out,lo,hi,only=None):
    x,h,d=load(f); ds=listing(d); cs=callers(x,h); info=[]
    with open(out,"w") as o:
        for ci,q in enumerate(cs):
            ks=kept(x,q,h); r=at(x,q); y=x
            for k in ks: y=put(y,k,["APP","2000",at(x,k)])
            y=put(y,q,["APP","1001",at(y,q)]); reg=C.names(r)
            info.append(dict(region=tx(r)[:200],bits=size(r),kept=[tx(at(x,k))[:80] for k in ks],around=size(r)-sum(size(at(x,k)) for k in ks)))
            for n,dd in ds.items():
                if only is not None and (n,ci) not in only: continue
                t="(let %s (let (NEW %s) %s))"%("("+" ".join(tx(z) for z in y[1])+")",dd,tx(y[2]))
                env=y[1][0::2]+["NEW"]+scope(x,q)[len(y[1])//2:]
                al=[i for i,v in enumerate(env) if v=="NEW"]
                o.write("%s@c%d|%s|%s|%s|u f||%d|%d|6\n"%(n,ci,C.T_tok(t)," ".join(map(str,al)),"headList tailList chooseList listData unListData unMapData unConstrData",lo,hi))
    return ds,info
