"""Anti-unify every pair of subterms; report shared patterns (with holes) whose outlining saves bits."""
import sys; sys.path.insert(0,'lab')
import uplc, cost
B=lambda t: uplc.bits(t,0) if not has_bytes(t) else uplc.bits(t,0)
def kids(t):
    k=t[0]
    if k in("lam","force","delay"): return [t[1]]
    if k=="app": return [t[1],t[2]]
    if k in("case",): return [t[1],*t[2]]
    if k=="constr": return list(t[2])
    return []
def has_bytes(t): return t[0]=="con" and t[1]=="bytes" or any(map(has_bytes,kids(t)))
def named(t,env=()):   # de Bruijn -> unique binder ids so equal scopes compare equal
    global N
    k=t[0]
    if k=="var": return ("v",env[len(env)-1-t[1]])
    if k=="lam":
        N+=1; n=N; return ("lam",named(t[1],(*env,n)),n)
    if k in("force","delay"): return (k,named(t[1],env))
    if k=="app": return ("app",named(t[1],env),named(t[2],env))
    if k=="case": return ("case",named(t[1],env),[named(b,env) for b in t[2]])
    if k=="constr": return ("constr",t[1],[named(b,env) for b in t[2]])
    return t
def nk(t): return kids(t)
def sz(t):
    k=t[0]
    if k=="v": return 12
    if k=="hole": return 12
    if k in("lam","force","delay"): return 4+sz(t[1])
    if k=="app": return 4+sz(t[1])+sz(t[2])
    if k=="case": return 5+sz(t[1])+sum(1+sz(b) for b in t[2])
    if k=="constr": return 13+sum(1+sz(b) for b in t[2])
    if k=="builtin": return 11
    if k=="error": return 4
    return {"int":18,"unit":10,"bool":11,"bytes":22}[t[1]]
def free(t,b=frozenset()):
    if t[0]=="v": return set() if t[1] in b else {t[1]}
    if t[0]=="hole": return set()
    if t[0]=="lam": return free(t[1],b|{t[2]})
    return set().union(*[free(x,b) for x in nk(t)]) if nk(t) else set()
def lgg(a,b,m,holes):
    """m maps binders of a to binders of b"""
    def hole():
        if (free(a)&set(m)) or (free(b)&set(m.values())): return None   # would capture
        for i,(x,y) in enumerate(holes):
            if x==a and y==b: return ("hole",i)
        holes.append((a,b)); return ("hole",len(holes)-1)
    if a[0]!=b[0]: return hole()
    k=a[0]
    if k=="v":
        if m.get(a[1],a[1])==b[1]: return a
        return hole()
    if k=="lam":
        n=len(holes); r=lgg(a[1],b[1],{**m,a[2]:b[2]},holes)
        if r is None: del holes[n:]; return hole()
        return ("lam",r,a[2])
    if k in("force","delay"):
        r=lgg(a[1],b[1],m,holes); return hole() if r is None else (k,r)
    if k=="app":
        n=len(holes); x=lgg(a[1],b[1],m,holes); y=x and lgg(a[2],b[2],m,holes)
        if not x or not y: del holes[n:]; return hole()
        return ("app",x,y)
    if k=="case":
        if len(a[2])!=len(b[2]): return hole()
        n=len(holes); rs=[lgg(x,y,m,holes) for x,y in zip(nk(a),nk(b))]
        if any(r is None for r in rs): del holes[n:]; return hole()
        return ("case",rs[0],rs[1:])
    return a if a==b else hole()
def inst(p,t,h,m):
    """does t match pattern p? fill h"""
    if p[0]=="hole":
        if free(t)&set(m.values()): return False
        if p[1] in h: return h[p[1]]==t
        h[p[1]]=t; return True
    if p[0]!=t[0]: return False
    if p[0]=="v": return m.get(p[1],p[1])==t[1]
    if p[0]=="lam": return inst(p[1],t[1],h,{**m,p[2]:t[2]})
    if p[0] in("force","delay","app"): return all(inst(x,y,h,m) for x,y in zip(nk(p),nk(t)))
    if p[0]=="case": return len(p[2])==len(t[2]) and all(inst(x,y,h,m) for x,y in zip(nk(p),nk(t)))
    return p==t
def show(t):
    k=t[0]
    if k=="v": return NAMES.get(t[1],f"v{t[1]}")
    if k=="hole": return f"?{t[1]}"
    if k=="lam": return f"(\\{NAMES.get(t[2],t[2])} {show(t[1])})"
    if k=="force": return "!"+show(t[1])
    if k=="app": return f"[{show(t[1])} {show(t[2])}]"
    if k=="case": return "(case "+" ".join(map(show,nk(t)))+")"
    if k=="builtin": return "#"+t[1]
    if k=="constr": return "(constr "+" ".join(map(show,nk(t)))+")"
    return str(t[-1])
NAMES={}
def names(t,u):
    if t[0]=="lam": NAMES[u[2]]=t[2]
    for a,b in zip(kids(t),nk(u)): names(a,b)
def subs(t):
    yield t
    for x in nk(t): yield from subs(x)
def analyse(path,top=14):
    global N; N=0; NAMES.clear()
    raw=cost.load(path); t=named(raw); names(raw,t); S=[x for x in subs(t) if sz(x)>12]
    seen={}
    for i in range(len(S)):
        for j in range(i+1,len(S)):
            if S[i][0]!=S[j][0]: continue
            h=[]; p=lgg(S[i],S[j],{},h)
            if p is None or p[0]=="hole" or len(h)>3: continue
            key=show(p)
            if key in seen: continue
            use=[]; 
            def walk(x):
                hh={}
                if sz(x)>12 and inst(p,x,hh,{}): use.append((x,hh)); [walk(a) for a in hh.values()]; return
                for y in nk(x): walk(y)
            walk(t)
            n=len(h); 
            if len(use)<2: seen[key]=None; continue
            old=sum(sz(x)-sum(sz(a) for a in hh.values()) for x,hh in use)
            new=8+4*n+sz(p)+sum(12+4*n for _ in use)
            seen[key]=(old-new,len(use),n)
    r=sorted([(v,k) for k,v in seen.items() if v],reverse=True)[:top]
    print("==",path,uplc.bits(raw),"bits")
    for (g,u,n),k in r: print(f"  {g:+4} bits  {u} uses {n} holes  {k[:170]}")
for p in sys.argv[1:]: analyse(p)
