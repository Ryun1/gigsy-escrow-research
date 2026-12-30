"""Multi-hole abstraction search (Stitch-style library learning / Scalus CCE generalised) scored with the real cost.
Named terms: ("var",name) ("lam",name,body) ("app",f,a) ("case",s,(b..)) ("constr",i,(..)) ("force",t) ("delay",t) leaves."""
import sys, itertools, heapq, time; sys.path.insert(0,'../../lab')
import uplc, cost, ctx
from functools import lru_cache
sys.setrecursionlimit(100000)
_n=[0]
def fresh(p='v'): _n[0]+=1; return f"{p}{_n[0]}"
def name(t,env=()):
    k=t[0]
    if k=="var": return ("var",env[len(env)-1-t[1]])
    if k=="lam": x=fresh(); return ("lam",x,name(t[1],env+(x,)))
    if k in("force","delay"): return (k,name(t[1],env))
    if k=="app": return ("app",name(t[1],env),name(t[2],env))
    if k=="case": return ("case",name(t[1],env),tuple(name(b,env) for b in t[2]))
    if k=="constr": return ("constr",t[1],tuple(name(b,env) for b in t[2]))
    return tuple(t)
def unname(t,env=()):
    k=t[0]
    if k=="var": return ("var",len(env)-1-max(i for i,n in enumerate(env) if n==t[1]),t[1])
    if k=="lam": return ("lam",unname(t[2],env+(t[1],)),t[1])
    if k in("force","delay"): return (k,unname(t[1],env))
    if k=="app": return ("app",unname(t[1],env),unname(t[2],env))
    if k=="case": return ("case",unname(t[1],env),[unname(b,env) for b in t[2]])
    if k=="constr": return ("constr",t[1],[unname(b,env) for b in t[2]])
    return t
def kids(t):
    k=t[0]
    if k=="lam": return (t[2],)
    if k in("force","delay"): return (t[1],)
    if k=="app": return (t[1],t[2])
    if k=="case": return (t[1],)+t[2]
    if k=="constr": return t[2]
    return ()
def rebuild(t,cs):
    k=t[0]
    if k=="lam": return ("lam",t[1],cs[0])
    if k in("force","delay"): return (k,cs[0])
    if k=="app": return ("app",cs[0],cs[1])
    if k=="case": return ("case",cs[0],tuple(cs[1:]))
    if k=="constr": return ("constr",t[1],tuple(cs))
    return t
@lru_cache(None)
def fv(t):
    if t[0]=="var": return frozenset([t[1]])
    s=frozenset().union(*[fv(c) for c in kids(t)]) if kids(t) else frozenset()
    return s-{t[1]} if t[0]=="lam" else s
def bits(t):
    k=t[0]
    if k=="var": return 12
    if k in("lam","force","delay"): return 4+bits(kids(t)[0])
    if k=="app": return 4+bits(t[1])+bits(t[2])
    if k=="builtin": return 11
    if k=="error": return 4
    if k=="case": return 5+bits(t[1])+sum(1+bits(b) for b in t[2])
    if k=="constr": return 13+sum(1+bits(b) for b in t[2])
    return {"int":18,"unit":10,"bool":11,"bytes":25}[t[1]]
def subst(t,x,v):
    if x not in fv(t): return t
    if t[0]=="var": return v
    return rebuild(t,[subst(c,x,v) for c in kids(t)])
def refresh(t,m={}):
    if t[0]=="var": return ("var",m.get(t[1],t[1]))
    if t[0]=="lam": x=fresh(); return ("lam",x,refresh(t[2],{**m,t[1]:x}))
    return rebuild(t,[refresh(c,m) for c in kids(t)])
def positions(t,p=(),sc=()):
    yield p,t,sc
    s2=sc+(t[1],) if t[0]=="lam" else sc
    for i,c in enumerate(kids(t)): yield from positions(c,p+(i,),s2)
def put(t,p,v):
    if not p: return v
    cs=list(kids(t)); cs[p[0]]=put(cs[p[0]],p[1:],v); return rebuild(t,cs)
def au(a,b):
    """anti-unify -> (template with ("hole",i), [(argA,argB)])"""
    holes=[]
    def go(a,b,ma,mb):
        if a[0]==b[0]:
            k=a[0]
            if k=="var":
                if ma.get(a[1])is not None or mb.get(b[1]) is not None:
                    if ma.get(a[1])==mb.get(b[1]): return ("var",ma[a[1]])
                    raise ValueError
                if a[1]==b[1]: return a
            elif k=="lam":
                x=fresh('p')
                try: return ("lam",x,go(a[2],b[2],{**ma,a[1]:x},{**mb,b[1]:x}))
                except ValueError: pass
            elif k in("builtin","error","con"):
                if a==b: return a
            elif len(kids(a))==len(kids(b)) and (k!="constr" or a[1]==b[1]):
                n=len(holes)
                try: return rebuild(a,[go(x,y,ma,mb) for x,y in zip(kids(a),kids(b))])
                except ValueError: del holes[n:]
        if fv(a)&set(ma) or fv(b)&set(mb): raise ValueError
        for i,h in enumerate(holes):
            if h==(a,b): return ("hole",i)
        holes.append((a,b)); return ("hole",len(holes)-1)
    try: return go(a,b,{},{}),holes
    except ValueError: return None,None
def match(T,t,n):
    H=[None]*n
    def go(T,t,m):
        if T[0]=="hole":
            if fv(t)&set(m): return False
            if H[T[1]] is None: H[T[1]]=t; return True
            return alpha(H[T[1]],t)
        if T[0]!=t[0]: return False
        k=T[0]
        if k=="var": return m.get(t[1],t[1])==T[1]
        if k=="lam": return go(T[2],t[2],{**m,t[1]:T[1]})
        if k in("builtin","error","con"): return T==t
        if k=="constr" and T[1]!=t[1]: return False
        a,b=kids(T),kids(t)
        return len(a)==len(b) and all(go(x,y,m) for x,y in zip(a,b))
    return H if go(T,t,{}) and all(h is not None for h in H) else None
@lru_cache(None)
def key(t): 
    def g(t,e):
        if t[0]=="var": return e.get(t[1],t[1])
        if t[0]=="lam": return ("L",g(t[2],{**e,t[1]:len(e)}))
        if not kids(t): return t
        return (t[0],t[1] if t[0]=="constr" else 0)+tuple(g(c,e) for c in kids(t))
    return g(t,{})
def alpha(a,b): return a==b or key(a)==key(b)
def fill(T,names):
    if T[0]=="hole": return ("var",names[T[1]])
    return rebuild(T,[fill(c,names) for c in kids(T)])
AW=ctx.AWARDS
def score(t,full=True):
    u=unname(t)
    try: rs=[uplc.evaluate(u,c) for c in (AW if full else AW)]
    except uplc.Fail: return None
    if any(r[0]!=("unit",()) for r in rs): return None
    b=uplc.bits(u); mem=sum(r[1] for r in rs)/len(rs); cpu=sum(r[2] for r in rs)/len(rs)
    return b*5.5+mem*.0577+cpu*.0000721, b, sum(r[3] for r in rs)/len(rs)
def valueish(t): return t[0] in("var","lam","builtin","con","delay") or (t[0]=="force" and valueish(t[1]) )
def simp(t):
    cs=[simp(c) for c in kids(t)]; t=rebuild(t,cs) if cs else t
    if t[0]=="app" and t[1][0]=="lam" and t[2][0] in("var",): return simp(subst(t[1][2],t[1][1],t[2]))
    if t[0]=="lam" and t[2][0]=="app" and t[2][2]==("var",t[1]) and t[1] not in fv(t[2][1]) and valueish(t[2][1]): return t[2][1]
    return t
def abstractions(t,lo=-30,maxh=3,callcost=2):
    """yields new terms with one extra shared abstraction"""
    pos=[(p,s,sc) for p,s,sc in positions(t) if s[0] in("app","case","lam","force","constr") and bits(s)>=26]
    seen=set()
    for i in range(len(pos)):
        for j in range(i+1,len(pos)):
            T,h=au(pos[i][1],pos[j][1])
            if T is None or T[0]=="hole" or len(h)>maxh: continue
            tb=bits_T(T)
            if tb<18: continue
            names=[f"H{q}" for q in range(len(h))]
            k=key(fill(T,names))
            if k in seen: continue
            seen.add(k)
            ms=[]; n=len(h)
            occ=[0]*n
            def co(T):
                if T[0]=="hole": occ[T[1]]+=1
                for c in kids(T): co(c)
            co(T)
            def walk(t,p):
                H=match(T,t,n)
                if H:
                    ms.append((p,H,t))
                    for a in H: walk(a,p)          # nested matches inside the arguments
                else:
                    for i,c in enumerate(kids(t)): walk(c,p+(i,))
            walk(t,())
            if len(ms)<2: continue
            fixed=tb-12*sum(occ)
            gain=sum(fixed+sum((o-1)*bits(x) for o,x in zip(occ,H))-12-4*n for _,H,_ in ms)-(8+4*n+tb)
            if gain<lo: continue
            yield gain,T,len(h),ms
def bits_T(T):
    if T[0]=="hole": return 12
    if T[0]=="con": return bits(T)
    cs=kids(T)
    return {"var":12,"builtin":11,"error":4,"lam":4,"force":4,"delay":4,"app":4,"case":5+len(cs)-1,"constr":13+len(cs)}[T[0]]+sum(bits_T(c) for c in cs)
def at(t,p):
    for i in p: t=kids(t)[i]
    return t
def realise(t,T,n,ms):
    f=set(fv(fill(T,[f"H{q}" for q in range(n)])))-{f"H{q}" for q in range(n)}
    lca=ms[0][0]
    for p,_,_ in ms:
        while p[:len(lca)]!=lca: lca=lca[:-1]
    sc={p:s for p,_,s in positions(t)}
    places=[lca[:i] for i in range(len(lca)+1) if f<=set(sc[lca[:i]])]
    # keep the outermost, the innermost, and any just under a lambda
    if not places: return
    keep=[q for q in places if q in(places[0],places[-1]) or at(t,q[:-1])[0]=="lam"]
    for perm in itertools.permutations(range(n)):
        g=fresh('g')
        def rew(t):
            H=match(T,t,n)
            if H:
                c=("var",g)
                for q in perm: c=("app",c,refresh(rew(H[q])))
                return c
            return rebuild(t,[rew(c) for c in kids(t)]) if kids(t) else t
        u=rew(t)
        names=[fresh('a') for _ in range(n)]
        d=fill(T,names)
        for q in reversed(perm): d=("lam",names[q],d)
        d=refresh(d)
        for q in dict.fromkeys(keep):
            yield simp(put(u,q,("app",("lam",g,at(u,q)),d)))
def inline_lets(t,which):
    """inline applied-lambda bindings whose bound value is a lambda/partial and is in `which` (names by order)"""
    if t[0]=="app" and t[1][0]=="lam" and t[1][1] in which:
        x,b=t[1][1],t[1][2]; v=inline_lets(t[2],which); b=inline_lets(b,which)
        def s(u):
            if u==("var",x): return refresh(v)
            return rebuild(u,[s(c) for c in kids(u)]) if kids(u) else u
        return beta(s(b))
    return rebuild(t,[inline_lets(c,which) for c in kids(t)]) if kids(t) else t
def beta(t):
    cs=[beta(c) for c in kids(t)]; t=rebuild(t,cs) if cs else t
    if t[0]=="app" and t[1][0]=="lam":
        x,b=t[1][1],t[1][2]; n=count(b,x)
        if t[2][0]=="var" or n==1 and linear_first(b,x): return beta(subst(b,x,t[2]))
    return t
def count(t,x): return 1 if t==("var",x) else sum(count(c,x) for c in kids(t))
def linear_first(b,x):
    """x used once, not under a lambda or a non-first case branch: safe to inline"""
    if b==("var",x): return True
    if b[0]=="lam": return False
    for i,c in enumerate(kids(b)):
        if count(c,x): return linear_first(c,x) if not (b[0]=="case" and i>0) else False
    return False
def show(t): return uplc.text(unname(t))
