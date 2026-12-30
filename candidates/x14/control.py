"""control.py PLANT PREFIX: the control, from the plant file alone. Reads no other program, imports nothing that holds one (lay.py, sjobs.py), and uses no size from today's code.
Mechanical rules:
 helper   = the let-bound term that contains its own recursion ([x x]); its other branch, the one without the recursion, is what a hit returns
 callers  = every use of the helper outside its definition
 region   = from the use, climb until the parent is a builtin other than headList/tailList applied to us
 kept     = the largest parts of the region beside the use itself that are at least 19 bits and not just a builtin
 list     = a hit returns: any term of at most 23 bits over the names in scope there, 16 builtins, unit, false, true, error; that is atoms, \\_ atom, and \\z z
 limits   = the same for every convention and caller: 8 bits, then 6 more each round, until some convention has all its callers"""
import sys,re,json; from pathlib import Path
R0=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R0/"lab"),str(Path(__file__).resolve().parent)]
import uplc, tok as T
def tx(x):
    if isinstance(x,str): return x
    if x[0]=="APP": return "[%s]"%" ".join(map(tx,x[1:]))
    return "(%s)"%" ".join(tx(y) if not(isinstance(y,list) and x[0]=="let" and i==1) else "(%s)"%" ".join(map(tx,y)) for i,y in enumerate(x))
def binary(x):
    """applications one argument at a time"""
    if isinstance(x,str): return x
    if x[0]=="let": return ["let",[y if i%2==0 else binary(y) for i,y in enumerate(x[1])],binary(x[2])]
    y=[binary(z) for z in x]
    if x[0]=="APP":
        t=y[1]
        for a in y[2:]: t=["APP",t,a]
        return t
    if x[0]=="\\" and len(x)>3: return ["\\",x[1],binary(["\\"]+x[2:])]
    return y
def names(x,o=None):
    o=set() if o is None else o
    if isinstance(x,str): o.add(x)
    else: [names(y,o) for y in x[1:]]
    return o
def at(x,p):
    for i in p: x=x[i]
    return x
def put(x,p,v):
    if not p: return v
    y=list(x); y[p[0]]=put(x[p[0]],p[1:],v); return y
def walk(x,p=()):
    yield p,x
    if isinstance(x,list):
        for i,y in enumerate(x):
            if i>0 or not isinstance(y,str): yield from walk(y,p+(i,))
WORDS={"case","constr","\\","APP","let","unit","true","false","error","data"}
def size(x):
    t=tx(x); fr=sorted(n for n in names(x) if not n.startswith("#") and n not in WORDS and not re.fullmatch(r"-?\d+|[0-9a-f]{8,}",n)); s=uplc.parse("(\\ %s %s)"%(" ".join(fr) or "_",t)); return uplc.bits(s,0)-4*max(1,len(fr))
def scope(x,p):
    env=[]; 
    for i,k in enumerate(p):
        if x[0]=="\\" : env=env+x[1:-1]
        if x[0]=="let" and k==2: env=env+x[1][0::2]
        x=x[k]
    return env
def load(f):
    x=binary(uplc.read(uplc.tokens(Path(f).read_text()))); assert x[0]=="let"
    b=x[1]; hn=[n for n,e in zip(b[0::2],b[1::2]) if any(isinstance(y,list) and y[0]=="APP" and y[1]==y[2] for _,y in walk(e))]; assert len(hn)==1
    return x,hn[0],b[b.index(hn[0])+1]
def hit_place(d):
    c=[]
    for p,y in walk(d):
        if isinstance(y,list) and y[0]=="case" and len(y)==4:
            rec=[any(isinstance(z,list) and z[0]=="APP" and z[1]==z[2] and z[1] in scope(d,p) for _,z in walk(b)) for b in y[2:]]
            if rec==[True,False]: c.append(p+(3,))
            if rec==[False,True]: c.append(p+(2,))
    assert len(c)==1; return c[0]
def callers(x,h):
    o=[]
    for p,y in walk(x[2],(2,)):
        if y==h:
            q=p
            while True:
                q=q[:-1]; par=at(x,q[:-1])
                if par[0]=="APP" and q[-1]==2:
                    f=par[1]
                    while isinstance(f,list) and f[0]=="APP": f=f[1]
                    if isinstance(f,str) and f[0]=="#" and f not in("#headList","#tailList"): break
                if par[0]=="let": break
            o.append(q)
    return o
def depth(y,h):
    if y==h: return 0
    if isinstance(y,str): return 999
    return 1+min([depth(z,h) for z in y[1:]] or [999])
def kept(x,q,h):
    o=[]; use=q
    while at(x,use)!=h: # the use this region was climbed from: the outermost one on the way down
        y=at(x,use); c=[i for i in range(1,len(y)) if h in names(["",y[i]]) and h in names(["_",y[i]])]
        use=use+(min(c,key=lambda i:depth(y[i],h)),)
    def go(p):
        y=at(x,p)
        if use[:len(p)]!=p and isinstance(y,list) and size(y)>=19 and y[0]!="\\": o.append(p); return
        if isinstance(y,list):
            for i in range(1,len(y)):
                if not(y[0]=="\\" and i<len(y)-1): go(p+(i,))
    go(q); return o
BI="headList tailList dropList mkCons unConstrData unListData unMapData unIData equalsData lessThanEqualsInteger lessThanInteger constrData listData iData chooseList ifThenElse".split()
def hits(sc):
    a=["error","unit","false","true"]+sorted(set(n for n in sc if n!="_"))+["#"+b for b in BI]
    o=a+["(\\ _ %s)"%y for y in a]+["(\\ z z)"]
    return [t for t in o if size(uplc.read(uplc.tokens(t)))<=23]
def jobs(f,out,lo,hi,only=None):
    x,h,d=load(f); hp=hit_place(d); sc=scope(d,hp); L={}; ds={"H%d"%i:tx(put(d,hp,t)) for i,t in enumerate(hits(sc))}; cs=callers(x,h); info=[]
    with open(out,"w") as o:
        for ci,q in enumerate(cs):
            ks=kept(x,q,h); r=at(x,q)
            y=x
            for k in ks: y=put(y,k,["APP","2000",at(x,k)])
            y=put(y,q,["APP","1001",at(y,q)]); reg=names(r)
            info.append(dict(region=tx(r),bits=size(r),kept=[tx(at(x,k)) for k in ks],around=size(r)-sum(size(at(x,k)) for k in ks)))
            for n,dd in ds.items():
                if only and (n,ci) not in only: continue
                t="(let %s (let (NEW %s) %s))"%("("+" ".join(tx(z) for z in y[1])+")",dd,tx(y[2]))
                env=y[1][0::2]+["NEW"]+scope(x,q)[len(y[1])//2:]
                al=[i for i,v in enumerate(env) if v=="NEW" or v!=h and v!="_" and (v in reg or v in y[1][0::2])]
                o.write("%s@c%d|%s|%s|%s|u f||%d|%d|6\n"%(n,ci,T_tok(t)," ".join(map(str,al)),"headList tailList chooseList listData unListData unMapData unConstrData",lo,hi))
    return ds,info
def T_tok(t): return " ".join(T.tok(uplc.parse(t)))
if __name__=="__main__":
    ds,info=jobs(sys.argv[1],sys.argv[2]+".jobs",8,int(sys.argv[3])); print(len(ds),"conventions; plant's helper",size(load(sys.argv[1])[2]),"bits"); print(json.dumps(info,indent=0)[:3500])
    json.dump(dict(defs=ds,info=info),open(sys.argv[2]+".json","w"))
