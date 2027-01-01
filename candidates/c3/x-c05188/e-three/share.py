"""share.py: one helper with 0 to 3 parameters over all spellings of all parts at once.
A part has several spellings (hand-written, then closed under equal rewrites). For every pattern two spellings have in common, the
program's bits if it were named: every part takes whichever spelling is shortest with it. Bits by the onebit formula."""
import sys,re
from functools import lru_cache
FORCES={"headList":1,"tailList":1,"dropList":1,"mkCons":1,"chooseList":2,"sndPair":2,"fstPair":2,"nullList":1,"ifThenElse":1}
def tok(s): return re.findall(r"[()\[\]]|[^\s()\[\]]+",s)
def rd(ts):
    t=ts.pop(0)
    if t in '([':
        o=[] if t=='(' else ['APP']
        while ts[0] not in ')]': o.append(rd(ts))
        ts.pop(0); return o
    return t
# terms: v bound inside, f free name, L lambda, A application, C case, K constr, b builtin, c constant, @ another part, p parameter
def conv(x,env):
    if isinstance(x,str):
        if x in env: return ('v',len(env)-1-max(i for i,n in enumerate(env) if n==x))
        if x[0]=='#': return ('b',x[1:])
        if x[0]=='@': return ('@',x[1:])
        if x in('true','false','unit','error') or re.fullmatch(r'\d+',x): return ('c',x)
        return ('f',x)
    if x[0]=='APP':
        t=conv(x[1],env)
        for a in x[2:]: t=('A',t,conv(a,env))
        return t
    if x[0]=='\\':
        n=x[1:-1]; t=conv(x[-1],env+n)
        for _ in n: t=('L',t)
        return t
    if x[0]=='case': return ('C',)+tuple(conv(b,env) for b in x[1:])
    if x[0]=='constr': return ('K',x[1])+tuple(conv(b,env) for b in x[2:])
    raise SyntaxError(x)
P=lambda s: conv(rd(tok(s)),[])
def leaf(t):
    k=t[0]
    if k in 'vfp': return 16
    if k=='b': return 15+4*FORCES.get(t[1],0)
    if k=='c': return {'true':15,'false':15,'unit':14,'error':8}.get(t[1],22)
    return 4 if t[1][-1]=='4' else 0          # @x4: this spelling leaves a throwaway lambda to the next part
def kids(t):
    k=t[0]
    return (1,) if k=='L' else (1,2) if k=='A' else tuple(range(1,len(t))) if k=='C' else tuple(range(2,len(t))) if k=='K' else ()
CB={1:2,2:-1,3:-4}
@lru_cache(None)
def bits(t):
    k=t[0]
    if k=='L': return 4+bits(t[1])
    if k=='C': return CB[len(t)-2]+sum(map(bits,t[1:]))
    if k=='K': return 17-3*len(t[2:])+sum(map(bits,t[2:]))
    return bits(t[1])+bits(t[2]) if k=='A' else leaf(t)
@lru_cache(None)
def fv(t):
    k=t[0]
    if k=='v': return frozenset([t[1]])
    if k=='@' and t[1][0] in 'abcdep': return frozenset(range(40))   # these parts use the names bound round them
    if k=='L': return frozenset(i-1 for i in fv(t[1]) if i>0)
    r=frozenset()
    for i in kids(t): r|=fv(t[i])
    return r
def shift(t,d,c=0):
    k=t[0]
    if k=='v': return ('v',t[1]+d) if t[1]>=c else t
    if k=='L': return ('L',shift(t[1],d,c+1))
    ks=kids(t)
    return tuple(shift(x,d,c) if i in ks else x for i,x in enumerate(t)) if ks else t
def subst(t,a,n=0):
    k=t[0]
    if k=='v': return shift(a,n) if t[1]==n else ('v',t[1]-1) if t[1]>n else t
    if k=='L': return ('L',subst(t[1],a,n+1))
    ks=kids(t)
    return tuple(subst(x,a,n) if i in ks else x for i,x in enumerate(t)) if ks else t
def occ(t,n=0):
    k=t[0]
    if k=='v': return int(t[1]==n)
    if k=='L': return occ(t[1],n+1)
    return sum(occ(t[i],n) for i in kids(t))
N=('L',('b','headList')); H=lambda l:('A',('b','headList'),l); FST=('L',('L',('v',1)))
AR={'headList':1,'tailList':1,'unIData':1,'unConstrData':1,'unMapData':1,'unListData':1,'equalsData':2,'lessThanEqualsInteger':2,'constrData':2,'mkCons':2,'dropList':2,'chooseList':3}
def spine(t):
    a=[]
    while t[0]=='A': a.append(t[2]); t=t[1]
    return t,a[::-1]
def step(t):
    k=t[0]; f,a=spine(t)
    if f[0]=='b' and len(a)<AR.get(f[1],0): yield ('L',('A',shift(t,1),('v',0)))
    if f in(('f','W'),('f','O')) and len(a)==1: yield ('L',('A',shift(t,1),('v',0)))
    if k=='L' and t[1][0]=='A' and t[1][2]==('v',0) and occ(t[1][1])==0: yield shift(t[1][1],-1)
    if f==('b','equalsData') and len(a)==2: yield ('A',('A',f,a[1]),a[0])
    if k=='A':
        g,x=t[1],t[2]
        if g[0]=='C': yield ('C',g[1])+tuple(('A',b,x) for b in g[2:])
        if g[0]=='L' and (occ(g[1])==1 or x[0] in 'vfL'): yield subst(g[1],x)
        if x[0]=='C' and len(x)==3 and x[2][0]=='L' and x[2][1][0]=='L': yield ('C',x[1],('L',('L',('A',shift(g,2),x[2][1][1]))))
        if g==('b','headList'): yield ('C',x,FST)
        if f==('f','O') and len(a)==2: yield ('C',('A',('b','unConstrData'),a[1]),('L',('L',('C',('v',0),shift(a[0],2)))))
    if k=='C' and len(t)==3 and t[2]==N:
        s=t[1]
        if s[0]=='A' and s[1]==('b','unConstrData'):
            yield ('A',('A',('f','O'),FST),s[2]); yield H(('A',('b','sndPair'),s))
        else: yield H(('A',('b','tailList'),s))
    if t==N: yield ('L',('L',H(('v',0)))); yield ('L',('L',('C',('v',0),FST)))
def neigh(t):
    yield from step(t)
    for i in kids(t):
        for y in neigh(t[i]): yield t[:i]+(y,)+t[i+1:]
def close(ts,extra,cap):
    base=min(bits(t) for t in ts); seen=set(ts); q=list(ts)
    while q and len(seen)<cap*4:
        n=[]
        for t in q:
            for y in neigh(t):
                if y not in seen and bits(y)<=base+extra: seen.add(y); n.append(y)
        q=n
    return sorted(seen,key=lambda t:(t not in ts,bits(t)))[:max(cap,len(ts))]
@lru_cache(None)
def subs(t):
    r={t}
    for i in kids(t): r|=subs(t[i])
    return r
def gen(a,b,ps,d,mx):
    if a==b and all(i<d for i in fv(a)): return a
    if a[0]==b[0] and len(a)==len(b) and a[0] in 'LACK' and (a[0]!='K' or a[1]==b[1]):
        sv=len(ps); o=list(a[:kids(a)[0]]) if kids(a) else list(a); ok=True
        for i in kids(a):
            y=gen(a[i],b[i],ps,d+(a[0]=='L'),mx)
            if y is None: ok=False; break
            o.append(y)
        if ok: return tuple(o)
        del ps[sv:]
    if d and any(i<d for i in fv(a)|fv(b)): return None
    x=(shift(a,-d),shift(b,-d)) if d else (a,b)
    if x in ps: return ('p',ps.index(x))
    if len(ps)>=mx: return None
    ps.append(x); return ('p',len(ps)-1)
def match(p,t,d,m):
    if p[0]=='p':
        if d and any(i<d for i in fv(t)): return False
        x=shift(t,-d) if d else t
        if p[1] in m: return m[p[1]]==x
        m[p[1]]=x; return True
    if p[0]!=t[0] or len(p)!=len(t): return False
    ks=kids(p)
    if not ks: return p==t
    if p[0]=='K' and p[1]!=t[1]: return False
    return all(match(p[i],t[i],d+(p[0]=='L'),m) for i in ks)
def cost(t,p,memo):
    if t in memo: return memo[t]
    k=t[0]; ks=kids(t)
    r=sum(cost(t[i],p,memo) for i in ks)+(4 if k=='L' else CB[len(t)-2] if k=='C' else 17-3*len(ks) if k=='K' else 0) if ks else leaf(t)
    for q in (p if isinstance(p,list) else (p,)):
        if q[0]==k:
            m={}
            if match(q,t,0,m): r=min(r,16+sum(cost(x,p,memo) for x in m.values()))
    memo[t]=r; return r
def show(t,e=()):
    k=t[0]
    if k=='v': return e[-1-t[1]] if t[1]<len(e) else f'^{t[1]-len(e)}'
    if k=='f': return t[1]
    if k in 'pb@': return {'p':'?','b':'#','@':'@'}[k]+str(t[1])
    if k=='c': return t[1]
    if k=='L':
        n=[]
        while t[0]=='L': n.append('abcdefghijklmnopqrstuvwxyz'[len(e)+len(n)]); t=t[1]
        return '(\\ '+' '.join(n)+' '+show(t,tuple(e)+tuple(n))+')'
    if k=='A': f,a=spine(t); return '['+' '.join(show(x,e) for x in [f]+a)+']'
    if k=='C': return '(case '+' '.join(show(x,e) for x in t[1:])+')'
    return f'(constr {t[1]} '+' '.join(show(x,e) for x in t[2:])+')'
def run(parts,extra,cap,mx,want,top=40,two=0):
    sp={n:close([P(s) for s in v],extra,cap) for n,v in parts.items()}
    first={n:bits(P(v[0])) for n,v in parts.items()}; base=sum(first.values())
    print('spellings',{n:len(v) for n,v in sp.items()},'bits of all parts',base,flush=True)
    pool=sorted({s for v in sp.values() for t in v for s in subs(t) if bits(s)>=20},key=repr); print('pieces',len(pool),flush=True)
    by={}; pats=set(); tots={}
    for s in pool: by.setdefault((s[0],len(s)),[]).append(s)
    for g in by.values():
        for i,a in enumerate(g):
            for b in g[i:]:
                for m in range(mx+1):
                    ps=[]; q=gen(a,b,ps,0,m)
                    if q and q[0]!='p' and bits(q)>=20: pats.add((q,len(ps)))
    print('patterns',len(pats),flush=True); out=[]
    for q,n in pats:
        memo={}; tot=4+4*n+bits(q); use=[]
        for nm,v in sp.items():
            c=min(cost(t,q,memo) for t in v); tot+=c
            if c<first[nm]: use.append((nm,c-first[nm]))
        tots[q,n]=tot
        if tot-base<=want: out.append((tot-base,show(q),use))
    out.sort(key=lambda x:(x[0],x[1]))
    if two:                                              # pairs of helpers, the first may use nothing of the second
        near=sorted(pats,key=lambda q:tots[q])[:two]; pr=[]
        for i,a in enumerate(near):
            for b in near[i+1:]:
                memo={}; tot=8+4*a[1]+4*b[1]+min(bits(a[0])+cost(b[0],a[0],{}),bits(b[0])+cost(a[0],b[0],{}))
                for v in sp.values(): tot+=min(cost(t,[a[0],b[0]],memo) for t in v)
                pr.append((tot-base,tots[a]-base,tots[b]-base,show(a[0]),show(b[0])))
        pr.sort(); print('pairs',len(pr)); [print(*x) for x in pr[:12]]
    for x in out[:top]: print(*x)
    return out
