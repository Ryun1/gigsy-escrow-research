"""Library learning on one program (after Stitch / babble): anti-unify every pair of subterms, let holes take the binders they mention
(second-order patterns), match each pattern against all subterms, and count the bits a let would save. Scope is checked by hand."""
import sys; sys.path.insert(0,'lab'); import uplc
n=[0]
def nm(t,env):
    k=t[0]
    if k=="var": return ("v",env[-1-t[1]])
    if k=="lam": n[0]+=1; x=f"{t[2]}_{n[0]}"; return ("lam",x,nm(t[1],env+[x]))
    if k=="app": return ("app",nm(t[1],env),nm(t[2],env))
    if k in("force","delay"): return (k,nm(t[1],env))
    if k=="case": return ("case",nm(t[1],env),*[nm(b,env) for b in t[2]])
    if k=="constr": return ("constr",t[1],*[nm(b,env) for b in t[2]])
    return ("leaf",t)
def sz(t):
    k=t[0]
    if k=="v": return 12
    if k=="hole": return 12+16*len(t[2])
    if k=="leaf": return 90 if t[1][:2]==("con","data") else uplc.bits(t[1],0)
    if k=="lam": return 4+sz(t[2])
    if k in("app","force","delay"): return 4+sum(map(sz,t[1:]))
    if k=="case": return 5+sz(t[1])+sum(1+sz(b) for b in t[2:])
    if k=="constr": return 5+uplc.varint(t[1])+sum(1+sz(b) for b in t[2:])
def fv(t):
    k=t[0]
    if k=="v": return {t[1]}
    if k=="leaf": return set()
    if k=="lam": return fv(t[2])-{t[1]}
    return set().union(*[fv(x) for x in t[1:] if isinstance(x,tuple)]) if len(t)>1 else set()
def subs(t):
    yield t
    for x in t[1:]:
        if isinstance(x,tuple) and x and x[0] in("v","lam","app","force","delay","case","constr","leaf"): yield from subs(x)
def ren(t,m):
    k=t[0]
    if k=="v": return ("v",m.get(t[1],t[1]))
    if k=="leaf": return t
    return tuple(ren(x,m) if isinstance(x,tuple) else m.get(x,x) if k=="lam" else x for x in t)
def lgg(a,b):
    holes=[]
    def go(a,b,ma,mb):   # ma, mb: local binder -> pattern name
        if a[0]==b[0]:
            k=a[0]
            if k=="v":
                x,y=ma.get(a[1]),mb.get(b[1])
                if x==y and (x or a[1]==b[1]): return ("v",x or a[1])
            elif k=="leaf":
                if a==b: return a
            elif k=="lam":
                p=f"@{len(ma)}"; return ("lam",p,go(a[2],b[2],{**ma,a[1]:p},{**mb,b[1]:p}))
            elif len(a)==len(b) and (k!="constr" or a[1]==b[1]):
                return (k,*[go(x,y,ma,mb) if isinstance(x,tuple) else x for x,y in zip(a[1:],b[1:])])
        A,B=ren(a,ma),ren(b,mb); loc=tuple(sorted(x for x in fv(A)|fv(B) if x[0]=="@"))
        for i,(P,Q,l) in enumerate(holes):
            if (P,Q)==(A,B): return ("hole",i,l)
        holes.append((A,B,loc)); return ("hole",len(holes)-1,loc)
    return go(a,b,{},{}),holes
def match(p,t):
    got={}
    def go(p,t,m):
        if p[0]=="hole":
            T=ren(t,m)
            if not {x for x in fv(T) if x[0]=="@"}<=set(p[2]): return False
            if p[1] in got: return got[p[1]]==T
            got[p[1]]=T; return True
        if p[0]!=t[0]: return False
        k=p[0]
        if k=="v": return p[1]==m.get(t[1],t[1])
        if k=="leaf": return p==t
        if k=="lam": return go(p[2],t[2],{**m,t[1]:p[1]})
        return len(p)==len(t) and all(go(x,y,m) if isinstance(x,tuple) else x==y for x,y in zip(p[1:],t[1:]))
    return got if go(p,t,{}) else None
def show(t):
    k=t[0]
    if k=="v": return t[1]
    if k=="hole": return f"?{t[1]}"+("("+",".join(t[2])+")" if t[2] else "")
    if k=="leaf": x=t[1]; return x[1] if x[0]=="builtin" else str(x[-1])
    if k=="lam": return f"(\\{t[1]} {show(t[2])})"
    if k=="force": return show(t[1])
    return ("[" if k=="app" else "("+k+" ")+" ".join(show(x) if isinstance(x,tuple) else str(x) for x in t[1:])+("]" if k=="app" else ")")
for f in sys.argv[1:]:
    T=nm(uplc.parse(open(f).read()),[]); S=[s for s in subs(T) if s[0] not in("v","leaf")]; seen={}; print(f,"total",sz(T),"subterms",len(S))
    for i in range(len(S)):
        for j in range(i):
            p,h=lgg(S[i],S[j])
            if p[0]=="hole" or len(h)>3: continue
            key=show(p)
            if key in seen: continue
            use=[];
            for s in S:
                g=match(p,s)
                if g is not None: use.append((s,g))
            gain=0
            for s,g in use: gain+=sz(s)-12-sum(4+sz(a)+4*len(dict((x[1],x[2]) for x in subsH(p))[i2]) for i2,a in g.items()) if False else sz(s)-12-sum(4+sz(a) for a in g.values())
            loc={}
            def H(q):
                if q[0]=="hole": loc[q[1]]=len(q[2])
                for x in q[1:]:
                    if isinstance(x,tuple) and x and isinstance(x[0],str) and x[0] in("v","hole","lam","app","force","delay","case","constr","leaf"): H(x)
            H(p); gain-=sum(4*loc[i2] for _,g in use for i2 in g)
            seen[key]=(gain-(sz(p)+4*len(h)+8),len(use),len(h))
    for k,(g,u,h) in sorted(seen.items(),key=lambda x:-x[1][0])[:14]: print(f"{g:+5d} bits  uses {u} holes {h}  {k[:150]}")
