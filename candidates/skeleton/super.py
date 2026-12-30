"""Greedy/one-step rewrite search on named terms: abstraction of repeated patterns (<=2 holes), inlining, eta, swaps."""
import sys, math, itertools
from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parent.parent/'lab'))
import uplc,cost,ctx
cnt=itertools.count()
def named(t,env=()):
    k=t[0]
    if k=='var': return ('var',env[len(env)-1-t[1]])
    if k=='lam':
        n=f"{t[2]}_{next(cnt)}"; return ('lam',n,named(t[1],(*env,n)))
    if k=='app': return ('app',named(t[1],env),named(t[2],env))
    if k in('force','delay'): return (k,named(t[1],env))
    if k=='case': return ('case',named(t[1],env),tuple(named(b,env) for b in t[2]))
    if k=='constr': return ('constr',t[1],tuple(named(b,env) for b in t[2]))
    return tuple(t)
def deb(t,env=()):
    k=t[0]
    if k=='var': return ('var',len(env)-1-max(i for i,n in enumerate(env) if n==t[1]),t[1])
    if k=='lam': return ('lam',deb(t[2],(*env,t[1])),t[1])
    if k=='app': return ('app',deb(t[1],env),deb(t[2],env))
    if k in('force','delay'): return (k,deb(t[1],env))
    if k in('case','constr'):
        return (k,deb(t[1],env) if k=='case' else t[1],[deb(b,env) for b in t[2]])
    return t
def kids(t):
    k=t[0]
    if k=='lam': return (t[2],)
    if k=='app': return (t[1],t[2])
    if k in('force','delay'): return (t[1],)
    if k=='case': return (t[1],*t[2])
    if k=='constr': return t[2]
    return ()
def rebuild(t,ks):
    k=t[0]
    if k=='lam': return ('lam',t[1],ks[0])
    if k in('app',): return ('app',*ks)
    if k in('force','delay'): return (k,ks[0])
    if k=='case': return ('case',ks[0],tuple(ks[1:]))
    if k=='constr': return ('constr',t[1],tuple(ks))
    return t
def fv(t):
    if t[0]=='var': return {t[1]}
    s=set().union(*map(fv,kids(t))) if kids(t) else set()
    return s-{t[1]} if t[0]=='lam' else s
def subs(t,path=()):
    yield path,t
    for i,c in enumerate(kids(t)): yield from subs(c,path+(i,))
def head(t):
    k=t[0]
    return (k,) if k in('app','force','delay','lam') else (k,len(t[2])) if k=='case' else (k,t[1],len(t[2])) if k=='constr' else t
def anti(a,b,ren,holes,maxh):
    """pattern or None; ren maps b's bound names to a's; holes: list of (ta,tb)"""
    if head(a)==head(b) and a[0]!='var':
        if a[0]=='lam':
            r=anti(a[2],b[2],{**ren,b[1]:a[1]},holes,maxh); return r and ('lam',a[1],r)
        ks=[]
        for x,y in zip(kids(a),kids(b)):
            r=anti(x,y,ren,holes,maxh)
            if r is None: return None
            ks.append(r)
        return rebuild(a,ks) if ks else a
    if a[0]==b[0]=='var' and ren.get(b[1],b[1])==a[1]: return a
    inner=set(ren.values())
    if fv(a)&inner or fv(b)&set(ren): return None
    for i,(x,y) in enumerate(holes):
        if x==a and y==b: return ('hole',i)
    if len(holes)>=maxh: return None
    holes.append((a,b)); return ('hole',len(holes)-1)
def match(p,t,ren,hs):
    if p[0]=='hole':
        if fv(t)&set(ren.values()): return False   # ren: pattern bound -> term bound
        if p[1] in hs: return hs[p[1]]==t
        hs[p[1]]=t; return True
    if p[0]=='var': return t[0]=='var' and ren.get(p[1],p[1])==t[1]
    if head(p)!=head(t): return False
    if p[0]=='lam': return match(p[2],t[2],{**ren,p[1]:t[1]},hs)
    return all(match(x,y,ren,hs) for x,y in zip(kids(p),kids(t)))
def pfv(p):
    if p[0]=='hole': return set()
    if p[0]=='var': return {p[1]}
    s=set().union(*map(pfv,kids(p))) if kids(p) else set()
    return s-{p[1]} if p[0]=='lam' else s
def fill(p,order):
    if p[0]=='hole': return ('var',f"H{p[1]}")
    return rebuild(p,[fill(c,order) for c in kids(p)]) if kids(p) else p
def fresh(t,ren={}):
    if t[0]=='var': return ('var',ren.get(t[1],t[1]))
    if t[0]=='lam':
        n=f"{t[1].split('_')[0]}_{next(cnt)}"; return ('lam',n,fresh(t[2],{**ren,t[1]:n}))
    return rebuild(t,[fresh(c,ren) for c in kids(t)]) if kids(t) else t
def etas(t):
    # \x. [f x] -> f
    if t[0]=='lam' and t[2][0]=='app' and t[2][2]==('var',t[1]) and t[1] not in fv(t[2][1]): return t[2][1]
    return t
def replace(t,p,name,order):
    hs={}
    if match(p,t,{},hs):
        r=('var',name)
        for i in order: r=('app',r,replace(hs[i],p,name,order))
        return r
    return etas(rebuild(t,[replace(c,p,name,order) for c in kids(t)])) if kids(t) else t
def bind(t,p,order):
    """bind pattern p as a helper at the shallowest scope that has its free vars"""
    need=pfv(p); name=f"g_{next(cnt)}"
    body=('X',)
    lam=fill(p,order)
    for i in reversed(order): lam=('lam',f"H{i}",lam)
    lam=fresh(etas(lam))
    def go(t,have):
        if need<=have:
            return ('app',('lam',name,replace(t,p,name,order)),lam)
        return rebuild(t,[go(c,have|({t[1]} if t[0]=='lam' else set())) for c in kids(t)]) if kids(t) else t
    return go(t[2],set()) and ('lam',t[1],go(t[2],{t[1]}))
def subst(t,n,v):
    if t==('var',n): return fresh(v)
    return rebuild(t,[subst(c,n,v) for c in kids(t)]) if kids(t) else t
def inlines(t):
    for path,s in subs(t):
        if s[0]=='app' and s[1][0]=='lam': yield 'inline '+s[1][1],put(t,path,subst(s[1][2],s[1][1],s[2]))
def put(t,path,new):
    if not path: return new
    ks=list(kids(t)); ks[path[0]]=put(ks[path[0]],path[1:],new); return rebuild(t,ks)
def lin(t):
    d=deb(t); b=uplc.bits(d)
    try: s=cost.score(d)
    except (uplc.Fail,AssertionError,RecursionError): return None
    rt=s['mem']*.0577+s['cpu']*.0000721
    return b*5.5+rt,b,rt,s
def pretty(p):
    k=p[0]
    if k=='hole': return f"?{p[1]}"
    if k=='var': return p[1]
    if k=='lam': return f"(\\{p[1]} {pretty(p[2])})"
    if k=='app': return f"[{pretty(p[1])} {pretty(p[2])}]"
    if k=='force': return '!'+pretty(p[1])
    if k=='builtin': return p[1]
    if k in('case','constr'): return f"({k} "+' '.join(map(pretty,kids(p)))+')'
    return str(p[-1])
def patterns(t,maxh=2):
    ss=[s for _,s in subs(t) if s[0] not in('var','builtin','con','error')]
    seen={}
    for a,b in itertools.combinations(ss,2):
        if head(a)!=head(b): continue
        hs=[]; p=anti(a,b,{},hs,maxh)
        if p is None or p[0]=='hole': continue
        n=sum(1 for _ in subs(p))
        if n-len(hs)<3: continue
        key=repr(pretty(p))
        if key not in seen: seen[key]=(p,len(hs))
    return seen.values()
def step(t,top=12,slack=0):
    base=lin(t); out=[]
    for p,h in patterns(t):
        for order in itertools.permutations(range(h)):
            try: n=bind(t,p,order); b=uplc.bits(deb(n))
            except (ValueError,RecursionError): continue
            if b>base[1]+30+slack: continue
            r=lin(n)
            if r: out.append((r[0],r[1],r[2],'abstract '+pretty(p)[:150],n))
    for d,n in inlines(t):
        r=lin(n)
        if r: out.append((r[0],r[1],r[2],d,n))
    out.sort(key=lambda x:x[0]); return base,out[:top]
if __name__=='__main__':
    t=named(uplc.parse(Path(sys.argv[1]).read_text()))
    base,o=step(t,int(sys.argv[2]) if len(sys.argv)>2 else 15)
    print(f"base linear {base[0]:.0f} bits {base[1]} rt {base[2]:.0f}")
    for l,b,r,d,_ in o: print(f"{l-base[0]:+7.1f}  {b-base[1]:+4d} bits  rt {r-base[2]:+6.0f}  {d}")
