"""Exhaustive template sharing: every pattern with holes that two or more subterms have in common, scored in exact bits
(def + binder 8 + each use 12 + 4 a hole + arguments). Usage: cse.py FILE.src [inline] [beam]"""
import sys, itertools
sys.path.insert(0,'lab'); import uplc
sys.setrecursionlimit(10000)
C=itertools.count()
def conv(t,env=()):
    k=t[0]
    if k=='var': return ('v',env[len(env)-1-t[1]])
    if k=='lam': n=next(C); return ('l',n,conv(t[1],env+(n,)))
    if k=='app': return ('a',conv(t[1],env),conv(t[2],env))
    if k=='force': return ('f',conv(t[1],env))
    if k=='case': return ('c',conv(t[1],env),*[conv(b,env) for b in t[2]])
    if k=='constr': return ('k',t[1],*[conv(b,env) for b in t[2]])
    return ('x',t)
def size(t):
    k=t[0]
    if k in 'vh': return 12
    if k=='l': return 4+size(t[2])
    if k=='a': return 4+size(t[1])+size(t[2])
    if k=='f': return 4+size(t[1])
    if k=='c': return 4+len(t)-1+sum(map(size,t[1:]))
    if k=='k': return 13+len(t)-2+sum(map(size,t[2:]))
    c=t[1]
    if c[0]=='con' and c[1]=='data': return 26+4*len(c[2])+4
    return uplc.bits(c,0)
def subs(t):
    yield t
    for x in t[1:]:
        if isinstance(x,tuple) and t[0]!='x': yield from subs(x)
def fv(t,b=frozenset()):
    if t[0]=='v': return set() if t[1] in b else {t[1]}
    if t[0]=='l': return fv(t[2],b|{t[1]})
    if t[0] in 'xh': return set()
    return set().union(*[fv(x,b) for x in t[1:] if isinstance(x,tuple)])
def subst(t,m):
    if t[0]=='v': return m.get(t[1],t)
    if t[0]=='l': return ('l',t[1],subst(t[2],m))
    if t[0] in 'xh': return t
    return (t[0],*[subst(x,m) if isinstance(x,tuple) else x for x in t[1:]])
def fresh(t,m={}):
    if t[0]=='v': return ('v',m.get(t[1],t[1]))
    if t[0]=='l': n=next(C); return ('l',n,fresh(t[2],{**m,t[1]:n}))
    if t[0] in 'xh': return t
    return (t[0],*[fresh(x,m) if isinstance(x,tuple) else x for x in t[1:]])
class No(Exception): pass
def au(s,t,holes,env):   # env: pairs of binders inside the template
    if s[0]==t[0]:
        k=s[0]
        if k=='v':
            for i,(a,b) in enumerate(reversed(env)):
                if s[1]==a or t[1]==b:
                    if s[1]==a and t[1]==b: return ('v',('b',len(env)-1-i))
                    break
            else:
                if s[1]==t[1]: return s
        elif k=='x':
            if s==t: return s
        elif k=='l': return ('l',('b',len(env)),au(s[2],t[2],holes,env+[(s[1],t[1])]))
        elif len(s)==len(t) and (k!='k' or s[1]==t[1]):
            return (k,*[au(x,y,holes,env) if isinstance(x,tuple) else x for x,y in zip(s[1:],t[1:])])
    if fv(s)&{a for a,_ in env} or fv(t)&{b for _,b in env}: raise No
    for i,(a,b) in enumerate(holes):
        if a==s and b==t: return ('h',i)
    holes.append((s,t)); return ('h',len(holes)-1)
def match(p,t,h,env):
    if p[0]=='h':
        if fv(t)&set(env): return False
        if p[1] in h: return alpha(h[p[1]])==alpha(t)
        h[p[1]]=t; return True
    if p[0]!=t[0]: return False
    if p[0]=='v': return (p[1][1]<len(env) and env[p[1][1]]==t[1]) if isinstance(p[1],tuple) else p[1]==t[1]
    if p[0]=='x': return p==t
    if p[0]=='l': return match(p[2],t[2],h,env+[t[1]])
    return len(p)==len(t) and all(match(x,y,h,env) if isinstance(x,tuple) else x==y for x,y in zip(p[1:],t[1:]))
def alpha(t,env=()):
    if t[0]=='v': return ('v',len(env)-1-env.index(t[1]) if t[1] in env else ('F',t[1]))
    if t[0]=='l': return ('l',alpha(t[2],env+(t[1],)))
    if t[0] in 'xh': return t
    return (t[0],*[alpha(x,env) if isinstance(x,tuple) else x for x in t[1:]])
def show(t):
    k=t[0]
    if k=='v': return f"v{t[1][1]}" if isinstance(t[1],tuple) else f"V{t[1]}"
    if k=='h': return f"?{t[1]}"
    if k=='l': return f"(\\{t[1][1] if isinstance(t[1],tuple) else t[1]}. {show(t[2])})"
    if k=='a': return f"[{show(t[1])} {show(t[2])}]"
    if k=='f': return '!'+show(t[1])
    if k=='x': return str(t[1][-1])
    return ('case' if k=='c' else 'constr')+'('+' '.join(show(x) if isinstance(x,tuple) else str(x) for x in t[1:])+')'
def templates(t,minocc=2):
    ss=[s for s in subs(t) if size(s)>18]; seen={}
    for i,s in enumerate(ss):
        for u in ss[i+1:]:
            if s[0]!=u[0]: continue
            h=[]
            try: p=au(s,u,h,[])
            except No: continue
            if p[0]=='h': continue
            key=repr(p)
            if key not in seen: seen[key]=(p,len(h))
    out=[]
    for p,n in seen.values():
        # choose non-overlapping instances (outermost first; nested ones inside holes are allowed and counted once)
        inst=[]
        def walk(t):
            h={}
            if match(p,t,h,[]):
                inst.append(t)
                for a in h.values(): walk(a)
                return
            if t[0] in 'xvh': return
            for x in t[1:]:
                if isinstance(x,tuple): walk(x)
        walk(t)
        occ=sum(1 for s in subs(p) if s[0]=='h'); extra=occ-n
        body=size(p); 
        if len(inst)<2: continue
        # each instance saves (body - 12*occ + duplicated args) and costs 12+4n ; the arguments stay
        dup=0
        for t0 in inst:
            h={}; match(p,t0,h,[]); 
            cnt={}
            for s in subs(p):
                if s[0]=='h': cnt[s[1]]=cnt.get(s[1],0)+1
            dup+=sum((c-1)*size(h[i]) for i,c in cnt.items())
        gain=len(inst)*(body-12*occ)+dup-len(inst)*(12+4*n)-(body+4*n+8)
        out.append((gain,len(inst),n,p))
    out.sort(key=lambda x:-x[0]); return out
def inline(t,only=None):
    if t[0]=='a' and t[1][0]=='l':
        return inline(subst_fresh(t[1][2],t[1][1],inline(t[2])))
    if t[0] in 'xvh': return t
    if t[0]=='l': return ('l',t[1],inline(t[2]))
    return (t[0],*[inline(x) if isinstance(x,tuple) else x for x in t[1:]])
def subst_fresh(t,n,v):
    if t[0]=='v': return fresh(v) if t[1]==n else t
    if t[0]=='l': return ('l',t[1],subst_fresh(t[2],n,v))
    if t[0] in 'xh': return t
    return (t[0],*[subst_fresh(x,n,v) if isinstance(x,tuple) else x for x in t[1:]])
def beta(t):  # [(\x. b) V] with b using x applied: leave; only the let form is inlined once
    return t
if __name__=='__main__':
    t=conv(uplc.parse(open(sys.argv[1]).read()))
    print('bits (no padding, no header)',size(t))
    if 'inline' in sys.argv: t=inline(t); print('inlined',size(t))
    for g,n,h,p in templates(t)[:int(sys.argv[-1]) if sys.argv[-1].isdigit() else 14]: print(g,'uses',n,'holes',h,show(p)[:230])
