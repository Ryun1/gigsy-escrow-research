"""watch.py FILE.src [N]: runs a program on N real test transactions (x10's witnesses plus an even spread of the kit's stored cases) and reports, for each program point
(body of a lambda, branch, bare builtin), what every variable in scope and every value waiting on the spine turned out to be, and which pairs were always equal.
Observation only: it can refute a claimed guarantee, never prove one."""
import sys, pickle, collections; sys.path[:0]=["lab/r2","lab","candidates/x10"]
import uplc, engine
from engine import D
FO=uplc.FORCES; AR=uplc.ARITY
class Fail(Exception): pass
def need(c):
    if not c: raise Fail
def D_(x,k): need(x.__class__ is D and x.k==k); return x.v
class Pr:
    __slots__=("a","b")
    def __init__(s,a,b): s.a=a;s.b=b
    def __eq__(s,o): return o.__class__ is Pr and s.a==o.a and s.b==o.b
    __hash__=None
def isL(x): need(x.__class__ in (list,tuple)); return x
def uc(d): t,f=D_(d,"C"); return Pr(t,list(f))
def cd(t,l): need(type(t) is int and t>=0 and l.__class__ is list and all(e.__class__ is D for e in l)); return D("C",(t,list(l)))
def le(a,b): need(type(a) is int and type(b) is int); return a<=b
def dr(n,l): need(type(n) is int); return isL(l)[max(n,0):]
def eqd(a,b): need(a.__class__ is D and b.__class__ is D); return a==b
def ite(c,a,b): need(type(c) is bool); return a if c else b
def hd(l): need(len(isL(l))>0); return l[0]
def tl(l): need(len(isL(l))>0); return l[1:]
def cons(x,l): return [x,*l] if l.__class__ is list and x.__class__ is D else (_ for _ in ()).throw(Fail())
def uld(d): return list(D_(d,"L"))
def und(d): return D_(d,"I")
def umd(d): return tuple(Pr(a,b) for a,b in D_(d,"M"))
def lt(a,b): need(type(a) is int and type(b) is int); return a<b
def eqi(a,b): need(type(a) is int and type(b) is int); return a==b
B=dict(headList=hd,tailList=tl,dropList=dr,mkCons=cons,ifThenElse=ite,chooseList=lambda l,a,b: a if not isL(l) else b,unConstrData=uc,unListData=uld,unMapData=umd,unIData=und,
 constrData=cd,equalsData=eqd,lessThanEqualsInteger=le,lessThanInteger=lt,equalsInteger=eqi,nullList=lambda l: not isL(l),fstPair=lambda p:p.a,sndPair=lambda p:p.b,unBData=lambda d:D_(d,"B"),
 iData=lambda n:D("I",n),listData=lambda l:D("L",list(l)),bData=lambda b:D("B",b))
class Lam:
    __slots__=("t","e")
    def __init__(s,t,e): s.t=t;s.e=e
class Blt:
    __slots__=("n","a")
    def __init__(s,n,a): s.n=n;s.a=a
class Kn:
    __slots__=("i","xs")
    def __init__(s,i,xs): s.i=i;s.xs=xs
class Del:
    __slots__=("t","e")
    def __init__(s,t,e): s.t=t;s.e=e
def strip(t):
    while t[0]=="force": t=t[1]
    return t
def run(term,ctx,hook,limit=20000):
    st=[("arg",ctx)]; t,e=term,(); n=0
    while True:
        # eval
        while True:
            n+=1; need(n<limit); k=t[0]; hook(t,e,st)
            if k=="var": v=e
            if k=="var":
                for _ in range(t[1]): v=v[1]
                v=v[0]; break
            if k=="lam": v=Lam(t,e); break
            if k=="app": st.append(("pend",t[2],e)); t=t[1]; continue
            if k=="case": st.append(("case",t[2],e)); t=t[1]; continue
            if k=="constr":
                if not t[2]: v=Kn(t[1],[]); break
                st.append(("con",t[1],[],t[2],1,e)); t=t[2][0]; continue
            if k=="force" and strip(t)[0]=="builtin": v=Blt(strip(t)[1],()); break
            if k=="builtin": v=Blt(t[1],()); break
            if k=="force": st.append(("force",)); t=t[1]; continue
            if k=="delay": v=Del(t[1],e); break
            if k=="error": raise Fail
            if k=="con":
                v={"int":lambda:t[2],"bool":lambda:t[2],"unit":lambda:(),"bytes":lambda:t[2],"data":lambda:engine.uncbor(bytes.fromhex(t[2]))}[t[1]]()
                if t[1]=="unit": v=None
                break
            raise NotImplementedError(k)
        # return
        while True:
            if not st: return v
            f=st.pop(); h=f[0]
            if h=="pend": st.append(("fun",v)); t,e=f[1],f[2]; break
            if h=="fun": v,a=f[1],v; f=("arg",a); h="arg"
            if h=="arg":
                a=f[1]
                if v.__class__ is Lam: e=(a,v.e); t=v.t[1]; break
                need(v.__class__ is Blt); a=(*v.a,a)
                v=B[v.n](*a) if len(a)==AR[v.n] else Blt(v.n,a); continue
            if h=="force": need(v.__class__ is Del); t,e=v.t,v.e; break
            if h=="con":
                _,i,xs,ts,j,e2=f; xs=xs+[v]
                if j<len(ts): st.append(("con",i,xs,ts,j+1,e2)); t,e=ts[j],e2; break
                v=Kn(i,xs); continue
            if h=="case":
                bs=f[1]
                if v.__class__ is Kn: i,xs=v.i,v.xs
                elif v.__class__ is Pr: i,xs=0,[v.a,v.b]
                elif v.__class__ is bool: i,xs=int(v),[]
                elif v.__class__ is int: i,xs=v,[]
                elif v is None: i,xs=0,[]
                elif v.__class__ in (list,tuple): i,xs=(0,[v[0],v[1:]]) if v else (1,[])
                else: raise Fail
                need(0<=i<len(bs) and (v.__class__ not in (Pr,) or len(bs)==1) and (v.__class__ not in (bool,list,tuple) or len(bs)<=2))
                for x in reversed(xs): st.append(("arg",x))
                t,e=bs[i],f[2]; break
# ---- points
def label(t,names,out,path,ctl):
    """mark lambda bodies, branches and builtin leaves in control position"""
    k=t[0]
    if ctl: out[id(t)]=(path,tuple(names),t)
    if k=="lam": label(t[1],names+[t[2]],out,path+"."+t[2],t[1][0]!="lam")
    elif k=="app": label(t[1],names,out,path,t[1][0] in("builtin","force")); label(t[2],names,out,path+"@",False)
    elif k=="case":
        label(t[1],names,out,path+"?",False)
        for i,b in enumerate(t[2]): label(b,names,out,path+f"/{i}",b[0]!="lam")
    elif k=="constr":
        for b in t[2]: label(b,names,out,path+"c",False)
def desc(v):
    c=v.__class__
    if c is D: return ("data",v.k+(str(v.v[0]) if v.k=="C" else ""),len(v.v[1]) if v.k=="C" else len(v.v) if v.k in "LM" else "")
    if c is int: return ("int",v if -3<v<10 else "big")
    if c is list: return ("list",len(v) if len(v)<4 else "4+", repr(v) if len(repr(v))<24 else "")
    if c is tuple: return ("pairs",len(v) if len(v)<3 else "3+")
    if c is Lam: return ("fn",v.t[2])
    if c is Blt: return ("builtin",v.n+f"/{len(v.a)}")
    if c is Kn: return ("constr",v.i,len(v.xs))
    if c is Pr: return ("pair",)
    if c is Del: return("delay",)
    return (repr(v),)
def eq(a,b):
    if a.__class__ is not b.__class__: return False
    if a is b: return True
    if a.__class__ in (D,int,bool,list,tuple,Pr): return a==b
    if a.__class__ is Blt: return a.n==b.n and len(a.a)==len(b.a) and all(map(eq,a.a,b.a))
    return a is None
def main(f,N):
    t=uplc.parse(open(f).read()); pts={}; label(t,[],pts,"",False)
    S={k:dict(n=0,ok=0,d=collections.defaultdict(collections.Counter),eq=None,spl=set()) for k in pts}
    import witness; G=[(None,x.runs()) for x in list(witness.T.values())+list(witness.W.values()) if x]
    K=pickle.load(open("candidates/x0/fast/kitcases.pkl","rb")); G+=K[::max(1,len(K)//N)]
    hits=[]; wrong=0; tot=0
    def hook(t,e,st):
        s=S.get(id(t))
        if s is None: return
        env=[];x=e
        while x: env.append(x[0]); x=x[1]
        names=pts[id(t)][1]; vals=dict(zip([f"{n}" for n in names],reversed(env)))
        i=1
        for fr in reversed(st):
            if fr[0]!="arg":
                s["spl"].add(fr[0]); break
            vals[f"~{i}"]=fr[1]; i+=1
        s["n"]+=1; hits.append(id(t)); s["spn"]=max(s.get("spn",0),i-1); s["mn"]=min(s.get("mn",99),i-1)
        for a,b in vals.items(): s["d"][a][desc(b)]+=1
        ks=list(vals); p={(a,b) for i,a in enumerate(ks) for b in ks[i+1:]} if s["eq"] is None else s["eq"]
        s["eq"]={(a,b) for a,b in p if (a not in vals or b not in vals) or eq(vals[a],vals[b])}
    for want,runs in G:
        ok=True
        for c in runs:
            hits.clear(); tot+=1
            try: r=run(t,c,hook) is None
            except Fail: r=False
            ok&=r
            if r:
                for h in set(hits): S[h]["ok"]+=1
        if want is not None and ok!=bool(want): wrong+=1
    print(f"## {f}: {tot} runs, {len(G)} transactions, {wrong} answers unlike the reference")
    for k,s in S.items():
        path,names,tt=pts[k]; print(f"\n@ {path}  [{tt[0]} {tt[1] if tt[0]=='builtin' or tt[0]=='var' else ''}] visits {s['n']}, in accepted runs {s['ok']}; waiting {s.get('mn')}..{s.get('spn')} then {sorted(s['spl'])}")
        for a,c in s["d"].items():
            show=[ " ".join(str(z) for z in d if z!="") + f"×{n}" for d,n in c.most_common(6)]; print(f"   {a:7} "+"; ".join(show)+(" …" if len(c)>6 else "")+("   <<ONE VALUE KIND" if len(c)==1 else ""))
        if s["eq"]: print("   equal:",sorted(s["eq"]))
if __name__=="__main__": main(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2500)
