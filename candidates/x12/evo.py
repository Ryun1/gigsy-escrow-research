"""evo.py START.src OUT.src SECONDS [SEED] [TEMP]: random small edits, kept when every test still agrees and the price doesn't rise."""
import sys,time,random,math,pickle
sys.path.insert(0,"lab");sys.path.insert(0,"lab/r2")
import uplc,engine,gen,price
from engine import run,comp,units
START,OUT,SECS=sys.argv[1],sys.argv[2],float(sys.argv[3]); random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 1); TEMP=float(sys.argv[5]) if len(sys.argv)>5 else 0
cfg=gen.load_config("round2"); ref=gen.reference(cfg)
AW=[c for r in price.contexts(cfg)[0] for c in r]
cache="candidates/x12/tests.pkl"
def build():
    yes=[];no=[]
    rnd=random.Random(7)
    for s in gen.suites(cfg):
        for i in {rnd.randrange(s.full) for _ in range(160)}:
            t=s.case(i)
            if not t.legal: continue
            rs=t.runs(); a=ref.answer(rs)
            if a>1: continue
            (yes if a==1 else no).append(rs)
    rnd.shuffle(yes);rnd.shuffle(no)
    return yes[:160],no[:1200]
YES,NO=build(); print(len(YES),len(NO),"tests",flush=True)
class PS: pass
def ans(f,rs):
    for c in rs:
        try: r=run(f,c)
        except engine.Over: return 3
        if r is None: return 0
    return 1
ORDER=list(NO)
def cost(t):
    b=uplc.bits(t)
    f=comp(t); m=c=0
    for x in AW:
        try: r=run(f,x)
        except engine.Over: return None
        if r is None: return None
        a,d=units(r); m+=a; c+=d
    return b*5.5+(m*.0577+c*.0000721)/len(AW), f, b
def ok(f):
    for rs in YES:
        if ans(f,rs)!=1: return False
    for i,rs in enumerate(ORDER):
        if ans(f,rs)==1:
            ORDER.insert(0,ORDER.pop(i)); return False
    return True
def shift(t,d,c=0):
    k=t[0]
    if k=="var":
        i=t[1]
        if i<c: return t
        if i+d<c: raise ValueError
        return ("var",i+d,t[2])
    if k=="lam": return ("lam",shift(t[1],d,c+1),t[2])
    if k in("force","delay"): return (k,shift(t[1],d,c))
    if k=="app": return ("app",shift(t[1],d,c),shift(t[2],d,c))
    if k=="case": return ("case",shift(t[1],d,c),[shift(b,d,c) for b in t[2]])
    if k=="constr": return ("constr",t[1],[shift(b,d,c) for b in t[2]])
    return t
def nodes(t):
    out=[]
    def go(t,env,path):
        out.append((t,env,path)); k=t[0]
        if k=="lam": go(t[1],(t[2],*env),(*path,1))
        elif k=="app": go(t[1],env,(*path,1)); go(t[2],env,(*path,2))
        elif k=="case":
            go(t[1],env,(*path,1))
            for i,b in enumerate(t[2]): go(b,env,(*path,(2,i)))
        elif k=="constr":
            for i,b in enumerate(t[2]): go(b,env,(*path,(2,i)))
    go(t,(),()); return out
engine.LIMIT[0]=engine.LIMIT[0]//15
def put(t,path,x):
    if not path: return x
    p=path[0]
    if isinstance(p,tuple):
        l=list(t[2]); l[p[1]]=put(l[p[1]],path[1:],x); return (t[0],t[1],l)
    r=list(t); r[p]=put(t[p],path[1:],x); return tuple(r)
def B(n):
    t=("builtin",n)
    for _ in range(uplc.FORCES.get(n,0)): t=("force",t)
    return t
BI=[B(n) for n in("headList","tailList","dropList","mkCons","unConstrData","unListData","unMapData","unIData","nullList","equalsData","constrData","ifThenElse","chooseList","sndPair","fstPair")]
ATOM=[("error",),("con","bool",False),("con","bool",True),("con","int",1),("con","int",0),("con","unit",())]
R=random; NC=[None,None]; CUR=[None]
def edit(t):
    ns=NC[1] if NC[0] is t else nodes(t)
    if t is CUR[0]: NC[:]=[t,ns]
    n,env,path=R.choice(ns); k=n[0]; m=R.random()
    V=lambda:(lambda i:("var",i,env[i]))(R.randrange(len(env))) if env else ATOM[0]
    if m<.22: x=V()
    elif m<.42:
        ch=[n[1],n[2]] if k=="app" else [n[1],*n[2]] if k=="case" else list(n[2]) if k=="constr" else [shift(n[1],-1)] if k=="lam" else []
        if not ch: return None
        x=R.choice(ch)
    elif m<.50: x=R.choice(ATOM)
    elif m<.56: x=R.choice(BI)
    elif m<.62: x=("app",R.choice(BI) if R.random()<.6 else V(),n)
    elif m<.67: x=("app",n,V() if R.random()<.8 else R.choice(ATOM))
    elif m<.71: x=("lam",shift(n,1),"z%d"%R.randrange(1000))
    elif m<.76 and k=="case" and len(n[2])>1:
        l=list(n[2]); 
        if R.random()<.5: l.pop()
        else: l.reverse()
        x=("case",n[1],l)
    elif m<.80 and k=="case": l=list(n[2]); l.insert(0,("error",)); x=("case",n[1],l)
    elif m<.86:   # copy another subterm that's in scope
        o,oe,op=R.choice(ns)
        try: x=shift(o,len(env)-len(oe)) if len(env)>=len(oe) and env[len(env)-len(oe):]==oe else shift(o,len(env)-len(oe)) 
        except ValueError: return None
    elif m<.92 and k=="app" and n[1][0]=="app": x=("app",("app",n[1][1],n[2]),n[1][2])
    elif m<.96 and k=="case": x=("app",n[2][0],n[1])
    elif k=="app": x=("case",n[2],[n[1]])
    else: return None
    return put(t,path,x)
def wf(t,d=0):
    k=t[0]
    if k=="var": return t[1]<d
    if k=="lam": return wf(t[1],d+1)
    if k in("force","delay"): return wf(t[1],d)
    if k=="app": return wf(t[1],d) and wf(t[2],d)
    if k in("case","constr"): return (k=="constr" or wf(t[1],d)) and all(wf(b,d) for b in t[2])
    return True
def src(t,env=()):
    """notation with unique names"""
    k=t[0]
    if k=="var": return env[t[1]]
    if k=="lam": v="v%d"%len(env); return f"(\\ {v} {src(t[1],(v,*env))})"
    if k=="app": return f"[{src(t[1],env)} {src(t[2],env)}]"
    if k=="force":
        while t[0]=="force": t=t[1]
        return "#"+t[1]
    if k=="builtin": return "#"+t[1]
    if k=="case": return "(case "+" ".join(src(b,env) for b in [t[1],*t[2]])+")"
    if k=="constr": return f"(constr {t[1]} "+" ".join(src(b,env) for b in t[2])+")"
    if k=="error": return "error"
    ty,v=t[1],t[2]
    return str(v) if ty=="int" else "unit" if ty=="unit" else str(v).lower() if ty=="bool" else f"(data {v})"
if __name__=="__main__":
    cur=uplc.parse(open(START).read()); c0,f,b=cost(cur); assert ok(f); best=c0; print("start",round(c0,1),b,flush=True)
    end=time.time()+SECS; n=p=0; seen=set()
    while time.time()<end:
        t=cur; CUR[0]=cur
        for _ in range(R.choice((1,1,2,2,3))):
            try: t2=edit(t)
            except (ValueError,IndexError): t2=None
            if t2 is None: break
            t=t2
        if t is cur or not wf(t): continue
        h=hash(repr(t))
        if h in seen: continue
        seen.add(h); n+=1
        try:
            if uplc.bits(t)*5.5+2300>c0+TEMP: continue
            r=cost(t)
        except (RecursionError,engine.Unsupported,IndexError,TypeError,ValueError,AttributeError,KeyError): continue
        if r is None or r[0]>c0+TEMP+1e-6: continue
        try: good=ok(r[1])
        except Exception: continue
        if good:
            p+=1; cur=t; c0=r[0]
            if c0<best-1e-6: best=c0; open(OUT,"w").write(src(t)+"\n"); print(f"{time.time()-end+SECS:.0f}s {n} tried: {best:.1f} bits {r[2]}",flush=True)
    print("done",n,p,round(best,1))
