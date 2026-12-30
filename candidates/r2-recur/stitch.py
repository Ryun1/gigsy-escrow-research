"""Library learning on a candidate: anti-unify every pair of subterms, price sharing the common pattern as one let-bound function.
Prints the abstractions with the best bit change (negative = smaller). First-order holes; a hole may repeat."""
import sys; sys.path.insert(0,'lab')
import uplc, cost
ctr=[0]
def name(t,env):
    k=t[0]
    if k=='var': return ('v',env[t[1]])
    if k=='lam': ctr[0]+=1; n=f"{t[2]}.{ctr[0]}"; return ('lam',n,name(t[1],[n]+env))
    if k in('app','force','delay'): return (k,*[name(x,env) for x in t[1:]])
    if k=='case': return ('case',len(t[2]),name(t[1],env),*[name(x,env) for x in t[2]])
    return tuple(t[:2]) if k in('builtin','error') else (k,t[1],t[2])
def sz(t):
    k=t[0]
    if k in('v','hole'): return 12
    if k=='lam': return 4+sz(t[2])
    if k in('app','force','delay'): return 4+sum(map(sz,t[1:]))
    if k=='case': return 5+t[1]+sum(map(sz,t[2:]))
    if k=='builtin': return 11
    if k=='con': return {'int':18,'bool':11,'unit':10,'bytes':26}[t[1]]
    return 4
def subs(t):
    yield t
    k=t[0]
    for x in (t[2:] if k in('lam','case') else t[1:] if k in('app','force','delay') else ()): yield from subs(x)
def fv(t):
    k=t[0]
    if k=='v': return {t[1]}
    if k=='lam': return fv(t[2])-{t[1]}
    s=set()
    for x in (t[2:] if k=='case' else t[1:] if k in('app','force','delay') else ()): s|=fv(x)
    return s
def show(t):
    k=t[0]
    if k=='v': return t[1].split('.')[0]
    if k=='hole': return f"?{t[1]}"
    if k=='lam': return f"(\\ {t[1].split('.')[0]} {show(t[2])})"
    if k=='app': return f"[{show(t[1])} {show(t[2])}]"
    if k in('force','delay'): return ('!' if k=='force' else '~')+show(t[1])
    if k=='case': return "(case "+" ".join(map(show,t[2:]))+")"
    return str(t[-1])
class No(Exception): pass
def au(a,b,sub,bnd):
    """anti-unify; bnd maps binders of a to binders of b"""
    if a[0]=='v' and b[0]=='v' and bnd.get(a[1])==b[1]: return a
    if a==b and not (fv(a)&set(bnd)): return a
    k=a[0]
    if k==b[0]:
        try:
            if k=='lam': return ('lam',a[1],au(a[2],b[2],sub,{**bnd,a[1]:b[1]}))
            if k in('app','force','delay'): return (k,*[au(x,y,sub,bnd) for x,y in zip(a[1:],b[1:])])
            if k=='case' and a[1]==b[1]: return ('case',a[1],*[au(x,y,sub,bnd) for x,y in zip(a[2:],b[2:])])
        except No: pass
    if fv(a)&set(bnd) or fv(b)&set(bnd.values()): raise No
    if (a,b) not in sub: sub[(a,b)]=len(sub)
    return ('hole',sub[(a,b)])
def match(p,t,env,bnd):
    if p[0]=='hole':
        if fv(t)&set(bnd.values()): return False
        if p[1] in env: return env[p[1]]==t
        env[p[1]]=t; return True
    if p[0]=='v': return t[0]=='v' and bnd.get(p[1],p[1])==t[1]
    if p[0]!=t[0]: return False
    if p[0]=='lam': return match(p[2],t[2],env,{**bnd,p[1]:t[1]})
    if p[0] in('app','force','delay'): return all(match(x,y,env,bnd) for x,y in zip(p[1:],t[1:]))
    if p[0]=='case': return p[1]==t[1] and all(match(x,y,env,bnd) for x,y in zip(p[2:],t[2:]))
    return p==t
def run(path,top=12):
    t=name(cost.load(path),[]); ss=[s for s in subs(t) if s[0] not in('v','con','error')]
    pats={}
    for i,a in enumerate(ss):
        for b in ss[i+1:]:
            sub={}
            try: p=au(a,b,sub,{})
            except No: continue
            if p[0]!='hole': pats[show(p)+str(fv(p))]=(p,len(sub))
    out=[]
    for p,k in pats.values():
        gain=n=0; 
        for s in ss:
            e={}
            if match(p,s,e,{}):
                g=sz(s)-12-sum(4+sz(x) for x in e.values())
                if g>0: gain+=g; n+=1        # upper bound: nested sites counted fully
        out.append((8+4*k+sz(p)-gain,n,show(p)))
    print(path,sz(t),len(out),"patterns")
    for r in sorted(out)[:top]: print("  %+d bits, %d uses: %s"%r)
if __name__=="__main__":
    for p in sys.argv[1:]: run(p)
