"""learn.py SECONDS FILE..: expands every non-recursive helper of a program, then finds the best helper dictionary by anti-unification + beam.
A state is (defs, body): defs = {name: closed term over refs}. Value = 5.5*bits + run time (no padding)."""
import sys, time, itertools, heapq
from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine, uplc, gen, price
cfg=gen.load_config("round2"); AW,RF=price.contexts(cfg)
def nz(t):
    k=t[0]
    if k=="var": return ("var",t[1],"v")
    if k=="lam": return ("lam",nz(t[1]),"v")
    if k=="app": return ("app",nz(t[1]),nz(t[2]))
    if k in("force","delay"): return ("bi",t) if k=="force" and t[1][0]=="builtin" else (k,nz(t[1]))
    if k=="builtin": return ("bi",t)
    if k in("case","constr"): return (k,nz(t[1]) if k=="case" else t[1],tuple(nz(b) for b in t[2]))
    return t
def kids(t):
    k=t[0]
    if k=="lam": return [(t[1],1)]
    if k=="app": return [(t[1],0),(t[2],0)]
    if k in("force","delay"): return [(t[1],0)]
    if k=="case": return [(t[1],0)]+[(b,0) for b in t[2]]
    if k=="constr": return [(b,0) for b in t[2]]
    return []
def mk(t,ks):
    k=t[0]
    if k=="lam": return ("lam",ks[0],"v")
    if k=="app": return ("app",ks[0],ks[1])
    if k in("force","delay"): return (k,ks[0])
    if k=="case": return ("case",ks[0],tuple(ks[1:]))
    if k=="constr": return ("constr",t[1],tuple(ks))
    return t
def vmap(t,f,d=0):
    if t[0]=="var": return f(t[1],d,t)
    ks=kids(t)
    return mk(t,[vmap(x,f,d+e) for x,e in ks]) if ks else t
def shift(t,n,c=0): return vmap(t,lambda i,d,v: ("var",i+n,"v") if i>=c+d else v) if n else t
def subst(b,x): return vmap(b,lambda i,d,v: shift(x,d) if i==d else ("var",i-1,"v") if i>d else v)
def free(t,d=0):
    if t[0]=="var": return {t[1]-d} if t[1]>=d else set()
    s=set()
    for x,e in kids(t): s|=free(x,d+e)
    return s
def count(t,i=0):
    if t[0]=="var": return t[1]==i
    return sum(count(x,i+e) for x,e in kids(t))
def value_(t): return t[0] in("lam","var","bi","ref","con","delay") or t[0]=="app" and t[1][0] in("bi","ref") and t[1] not in ONE and value_(t[2])
ONE={("bi",("builtin",n)) for n in("unConstrData","unIData","unListData","unMapData","unBData")}|{("bi",("force",("builtin",n))) for n in("headList","tailList")}
def strict(t,i=0):
    """variable i is evaluated whenever t is, not under a lambda, delay or branch"""
    if t[0]=="var": return t[1]==i
    if t[0]=="app": return strict(t[1],i) or strict(t[2],i)
    if t[0]=="case": return strict(t[1],i)
    if t[0]=="constr": return any(strict(b,i) for b in t[2])
    return False
def beta(t):
    ks=kids(t)
    if ks: t=mk(t,[beta(x) for x,_ in ks])
    if t[0]=="app" and t[1][0]=="lam" and (count(t[1][1])==1 and (value_(t[2]) or strict(t[1][1])) or count(t[1][1])==0 and value_(t[2]) or not kids(t[2]) and t[2][0]!="error"): return beta(subst(t[1][1],t[2]))
    return t
def eta(t):
    ks=kids(t)
    if ks: t=mk(t,[eta(x) for x,_ in ks])
    if t[0]=="lam" and t[1][0]=="app" and t[1][2]==("var",0,"v") and 0 not in free(t[1][1]) and t[1][1][0] in("app","ref","bi"): return shift(t[1][1],-1)
    return t
SZ={}
def sz(t):
    """bits, constants with data taken as 88"""
    if t in SZ: return SZ[t]
    k=t[0]
    if k in("var","ref"): r=12
    elif k in("lam","app","force","delay","error"): r=4+sum(sz(x) for x,_ in kids(t))
    elif k=="bi": r=uplc.bits(t[1],0)
    elif k in("case","constr"): r=5+(8 if k=="constr" else 0)+len(t[2])+sum(sz(x) for x,_ in kids(t))
    elif k=="hole": r=12
    else: r=uplc.bits(t,0)
    SZ[t]=r; return r
def refs(t):
    if t[0]=="ref": return {t[1]}
    s=set()
    for x,_ in kids(t): s|=refs(x)
    return s
def tidy(st):
    """inline helpers used once"""
    defs,body=dict(st[0]),st[1]
    while 1:
        for n in list(defs):
            u=nrefs(body,n)+sum(nrefs(v,n) for v in defs.values())
            if u<=1:
                d=defs.pop(n)
                def put(t,k=0):
                    if t==("ref",n): return d
                    ks=kids(t); return mk(t,[put(x) for x,_ in ks]) if ks else t
                body=eta(beta(put(body))); defs={m:eta(beta(put(v))) for m,v in defs.items()}; break
        else: return defs,body
def emit(st):
    defs,body=st; order=[]; seen=set()
    def go(n):
        if n in seen: return
        seen.add(n)
        for m in sorted(refs(defs[n])): go(m)
        order.append(n)
    for n in sorted(refs(body)): go(n)
    def res(t,env,d=0):
        if t[0]=="ref": return ("var",d+len(env)-1-env.index(t[1]),"v")
        if t[0]=="bi": return t[1]
        ks=kids(t)
        return mk(t,[res(x,env,d+e) for x,e in ks]) if ks else t
    t=res(body,order)
    for i in range(len(order)-1,-1,-1): t=("app",("lam",t,order[i]),res(defs[order[i]],order[:i]))
    return t
def val(t):
    f=engine.comp(t); m=c=0
    for rs in AW:
        for r in rs:
            try: x=engine.run(f,r)
            except engine.Over: return None
            if x is None: return None
            a,b=engine.units(x); m+=a; c+=b
    for rs in RF:
        for r in rs:
            try:
                if engine.run(f,r) is None: return None
            except engine.Over: return None
    return (m*engine.PRICE_MEM+c*engine.PRICE_CPU)/len(AW)
def au(a,b):
    """most specific common pattern, closed; holes (i). None when an inner-bound variable gets in the way."""
    holes={}; bad=[0]
    def cut(x,y,d):
        if any(i<d for i in free(x)|free(y)): bad[0]=1; return x
        k=(shift(x,-d),shift(y,-d)); holes.setdefault(k,len(holes)); return ("hole",holes[k])
    def go(x,y,d):
        if bad[0]: return x
        if x[0]=="var" or y[0]=="var":
            if x==y and x[1]<d: return x
            return cut(x,y,d)
        if x[0]!=y[0]: return cut(x,y,d)
        kx,ky=kids(x),kids(y)
        if not kx: return x if x==y else cut(x,y,d)
        if len(kx)!=len(ky) or (x[0]=="constr" and x[1]!=y[1]): return cut(x,y,d)
        return mk(x,[go(p,q,d+e) for (p,e),(q,_) in zip(kx,ky)])
    r=go(a,b,0); return None if bad[0] else (r,len(holes))
def match(p,t,h,d=0):
    if p[0]=="hole":
        if any(i<d for i in free(t)): return False
        s=shift(t,-d)
        if p[1] in h: return h[p[1]]==s
        h[p[1]]=s; return True
    if p[0]!=t[0]: return False
    kp,kt=kids(p),kids(t)
    if not kp: return p==t
    if len(kp)!=len(kt) or (p[0]=="constr" and p[1]!=t[1]): return False
    return all(match(x,y,h,d+e) for (x,e),(y,_) in zip(kp,kt))
def absd(p,perm):
    """pattern -> closed lambda taking holes in the order perm"""
    n=len(perm); pos={h:i for i,h in enumerate(perm)}
    def go(t,d):
        if t[0]=="hole": return ("var",d+n-1-pos[t[1]],"v")
        ks=kids(t); return mk(t,[go(x,d+e) for x,e in ks]) if ks else t
    r=go(p,0)
    for _ in range(n): r=("lam",r,"v")
    return eta(r)
def rewrite(t,p,name,perm,thr):
    h={}
    if match(p,t,h) and len(h)==len(perm):
        c=("ref",name)
        for i in perm: c=("app",c,h[i])
        if sz(t)-sz(c)>=thr:
            r=("ref",name)
            for i in perm: r=("app",r,rewrite(h[i],p,name,perm,thr))
            return r
    ks=kids(t); return mk(t,[rewrite(x,p,name,perm,thr) for x,_ in ks]) if ks else t
def subs(t,o):
    if sz(t)>=16 and kids(t): o.add(t)
    for x,_ in kids(t): subs(x,o)
def src(t,env=()):
    k=t[0]
    if k=="var": return env[len(env)-1-t[1]]
    if k=="ref": return t[1]
    if k=="bi": return src(t[1])
    if k=="lam":
        ns=[]
        while t[0]=="lam": ns.append(f"v{len(env)+len(ns)}"); t=t[1]
        return "(\\ "+" ".join(ns)+" "+src(t,(*env,*ns))+")"
    if k=="app": return f"[{src(t[1],env)} {src(t[2],env)}]"
    if k=="force" or k=="builtin":
        while t[0]=="force": t=t[1]
        return "#"+t[1]
    if k=="error": return "error"
    if k=="case": return "(case "+" ".join(src(b,env) for b in (t[1],*t[2]))+")"
    if k=="constr": return f"(constr {t[1]} "+" ".join(src(b,env) for b in t[2])+")"
    ty,v=t[1],t[2]
    return {"int":lambda:str(v),"unit":lambda:"unit","bool":lambda:str(v).lower(),"bytes":lambda:"$","data":lambda:f"(data {v})"}[ty]()
ctr=itertools.count()
def nrefs(t,n): return t[1]==n if t[0]=="ref" else sum(nrefs(x,n) for x,_ in kids(t))
def moves(st):
    defs,body=st; S=set(); subs(body,S)
    for d in defs.values(): subs(d,S)
    S=list(S); P=set()
    by={}
    for s in S: by.setdefault((s[0],len(kids(s))),[]).append(s)
    for g in by.values():
        for i,a in enumerate(g):
            for b in g[i:]:
                r=au(a,b)
                if r and r[1]<=3 and r[0][0]!="hole" and sz(r[0])>=20+12*0: P.add(r)
    cur=sz(body)+sum(sz(d)+8 for d in defs.values()); out={}
    for p,n in P:
        for perm in itertools.permutations(range(n)):
            for thr in (1,14):
                nm=f"f{next(ctr)}"; d=absd(p,perm)
                nb=eta(rewrite(body,p,nm,perm,thr)); nd={k:eta(rewrite(v,p,nm,perm,thr)) for k,v in defs.items()}
                u=nrefs(nb,nm)+sum(nrefs(v,nm) for v in nd.values())
                if u<2: continue
                nd[nm]=d
                b=sz(nb)+sum(sz(x)+8 for x in nd.values())
                if b<=cur+24: out[(nb,tuple(sorted(nd.items())))]=b
    return out
def start(path):
    t=nz(uplc.parse(Path(path).read_text())); defs={}
    def pull(t):
        """keep closed terms that apply themselves (loops) as definitions"""
        return t
    # peel top lets: closed definitions; loops stay as defs, the rest is inlined
    while t[0]=="app" and t[1][0]=="lam" and not free(t[2]):
        e=t[2]
        if "LOOP" if has_self(e) else "": 
            n=f"loop{len(defs)}"; defs[n]=e; t=subst(t[1][1],("ref",n))
        else: t=beta(subst(t[1][1],e))
    return {k:beta(v) for k,v in defs.items()},beta(t)
W=lambda i:("var",i,"v")
HL=("bi",("force",("builtin","headList"))); UC=("bi",("builtin","unConstrData")); SP=("bi",("force",("force",("builtin","sndPair"))))
KK=("lam",("lam",W(1),"v"),"v")
def isF(t): return t[0]=="case" and t[2]==(("lam",("lam",W(0),"v"),"v"),) and t[1][0]=="app" and t[1][1]==UC
def mut(t,ms,site=None):
    ks=kids(t); t=mk(t,[mut(x,ms) for x,_ in ks]) if ks else t
    if t[0]=="case" and len(t[2])==1 and isF(t[1]):
        x=t[1][1][2]; k=t[2][0]
        if k==KK:
            if "head" in ms: return ("app",HL,t[1])
        if "one" in ms and k!=KK: return ("case",("app",UC,x),(("lam",("lam",("case",W(0),(shift(k,2),)),"v"),"v"),))
        if "one1" in ms: return ("case",("app",UC,x),(("lam",("lam",("case",W(0),(shift(k,2),)),"v"),"v"),))
    if "snd" in ms and isF(t): return ("app",SP,t[1])
    return t
def has_self(t): return (t[0]=="app" and t[1][0]=="var" and t[1]==t[2]) or any(has_self(x) for x,_ in kids(t))
def value(st):
    t=emit(st); r=val(t)
    return None if r is None else (uplc.bits(t)*5.5+r,uplc.bits(t),r,t)
if __name__=="__main__":
    T=time.time(); lim=float(sys.argv[1]); B=16
    for a in sys.argv[2:]:
        f,*ms=a.split("+")
        t0=time.time(); st=start(f); st=({k:mut(v,ms) for k,v in st[0].items()},mut(st[1],ms)); v=value(st); o=nz(uplc.parse(Path(f).read_text())); ov=val(uplc.parse(Path(f).read_text())); ob=uplc.bits(uplc.parse(Path(f).read_text()))
        print(f"== {a}: original {ob*5.5+ov:.0f} ({ob} bits, run {ov:.0f}); expanded {v[0]:.0f} ({v[1]} bits, run {v[2]:.0f})",flush=True)
        beam=[(v[0],0,st)]; best=v; seen=set()
        for depth in range(6):
            c=[]
            for x,_,s in beam:
                if time.time()-t0>lim: break
                m=moves(s)
                for (nb,nd),b in heapq.nsmallest(60,m.items(),key=lambda y:y[1]):
                    ns=tidy((dict(nd),nb)); w=value(ns)
                    if w is None or w[3] in seen: continue
                    seen.add(w[3]); c.append((w[0],next(ctr),ns)); 
                    if w[0]<best[0]: best=w; bs=ns
            if not c: break
            beam=heapq.nsmallest(B,c); print(f"  depth {depth+1}: best here {beam[0][0]:.0f}, overall {best[0]:.0f} ({best[1]} bits, run {best[2]:.0f})  {time.time()-t0:.0f}s",flush=True)
        print("  best:",uplc.text(best[3]) if 0 else best[1:3]); 
        out=Path(__file__).parent/("learned-"+"+".join([Path(f).stem,*ms])+".src"); out.write_text(src(best[3])+"\n"); print("  "+" | ".join(k+"="+src(d) for k,d in bs[0].items()))
        import pickle; pickle.dump(best,open(Path(__file__).parent/("learned-"+"+".join([Path(f).stem,*ms])+".pkl"),"wb"))
