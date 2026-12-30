"""Greedy function-abstraction (anti-unification) + inlining over de Bruijn UPLC. usage: squash.py FILE [beam]"""
import sys, time; sys.path.insert(0,'lab')
import uplc, ctx
from ctx import *
def load(f):
    s=open(f).read(); ts=uplc.tokens(s); st=[]; out=[]
    for i,x in enumerate(ts):
        if x in '([': st.append(')' if x=='(' else ']')
        elif x in ')]':
            if x==']':
                while st and st[-1]==')': out.append(st.pop())
            assert st and st[-1]==x,('mismatch',' '.join(ts[max(0,i-12):i+3])); st.pop()
        out.append(x)
        if not st: break
    return ' '.join(out+st[::-1])
from uplc import bits
def kids(t):
    k=t[0]
    if k in('lam','force','delay'): return [t[1]]
    if k=='app': return [t[1],t[2]]
    if k=='case': return [t[1],*t[2]]
    if k=='constr': return list(t[2])
    return []
def rebuild(t,ks):
    k=t[0]
    if k=='lam': return ('lam',ks[0],t[2])
    if k in('force','delay'): return (k,ks[0])
    if k=='app': return ('app',ks[0],ks[1])
    if k=='case': return ('case',ks[0],list(ks[1:]))
    if k=='constr': return ('constr',t[1],list(ks))
    return t
def key(t):
    k=t[0]
    if k=='var': return ('v',t[1])
    if k=='con': return ('c',t[1],t[2])
    if k=='builtin': return ('b',t[1])
    if k=='constr': return ('constr',t[1],*map(key,t[2]))
    return (k,*map(key,kids(t)))
def shift(t,d,c=0):
    if t[0]=='var': return ('var',t[1]+d,'v') if t[1]>=c else t
    if t[0]=='lam': return ('lam',shift(t[1],d,c+1),t[2])
    ks=kids(t); return rebuild(t,[shift(x,d,c) for x in ks]) if ks else t
def subst(t,a,n=0):
    if t[0]=='var':
        if t[1]==n: return shift(a,n)
        return ('var',t[1]-1,'v') if t[1]>n else t
    if t[0]=='lam': return ('lam',subst(t[1],a,n+1),t[2])
    ks=kids(t); return rebuild(t,[subst(x,a,n) for x in ks]) if ks else t
def fv(t,d=0):
    if t[0]=='var': return {t[1]-d} if t[1]>=d else set()
    if t[0]=='lam': return fv(t[1],d+1)
    s=set()
    for x in kids(t): s|=fv(x,d)
    return s
def Bz(t): return bits(t)-24
B=Bz
def pbits(t):
    k=t[0]
    if k=='hole': return 12
    if k=='con' and t[1]=='bytes': return 23
    if k in('var','con','builtin','error'): return B(t)
    if k=='case': return 5+pbits(t[1])+sum(1+pbits(x) for x in t[2])
    if k=='constr': return 13+sum(1+pbits(x) for x in t[2])
    return 4+sum(map(pbits,kids(t)))
def head(t):
    k=t[0]
    return (k,len(t[2])) if k=='case' else (k,t[1],len(t[2])) if k=='constr' else (k,)
# lgg of a,b both seen at the root with free vars; da/db: depth difference handled by absolute levels
def lgg(a,la,b,lb,d,holes,mx):
    """la, lb: number of binders above each site's root; d: binders inside the pattern."""
    if a[0]==b[0]:
        if a[0]=='var':
            ia,ib=a[1],b[1]
            if ia<d and ia==ib: return a
            if ia>=d and ib>=d and la-(ia-d)==lb-(ib-d): return ('abs',la-1-(ia-d))
        elif a[0] in('con','builtin','error'):
            if key(a)==key(b): return a
        elif head(a)==head(b):
            ks=[]
            for x,y in zip(kids(a),kids(b)):
                r=lgg(x,la,y,lb,d+(a[0]=='lam'),holes,mx)
                if r is None: return None
                ks.append(r)
            return rebuild(a,ks)
    if any(v<d for v in fv(a)) or any(v<d for v in fv(b)): return None
    pa,pb=key(shift(a,-d)),key(shift(b,-d))
    for i,h in enumerate(holes):
        if h==(pa,pb): return ('hole',i)
    if len(holes)>=mx: return None
    holes.append((pa,pb)); return ('hole',len(holes)-1)
def absv(p):
    if p[0]=='abs': return {p[1]}
    s=set()
    for x in kids(p): s|=absv(x)
    return s
def match(p,t,l,d,sub):
    if p[0]=='hole':
        if any(v<d for v in fv(t)): return False
        s=shift(t,-d)
        if p[1] in sub: return key(sub[p[1]])==key(s)
        sub[p[1]]=s; return True
    if p[0]=='abs': return t[0]=='var' and t[1]>=d and l-1-(t[1]-d)==p[1]
    if p[0]!=t[0]: return False
    if p[0] in('var','con','builtin','error'): return key(p)==key(t)
    if head(p)!=head(t): return False
    return all(match(x,y,l,d+(p[0]=='lam'),sub) for x,y in zip(kids(p),kids(t)))
def abstract(T,p,n):
    """insert \\f under the innermost referenced binder; replace matches"""
    av=absv(p); lvl=max(av)+1 if av else 0
    def body(q,d):  # q placed at level lvl under n lams
        if q[0]=='hole': return ('var',d+(n-1-q[1]),'v')
        if q[0]=='abs': return ('var',d+n+(lvl-1-q[1]),'v')
        if q[0]=='lam': return ('lam',body(q[1],d+1),q[2])
        ks=kids(q); return rebuild(q,[body(x,d) for x in ks]) if ks else q
    f=body(p,0)
    for _ in range(n): f=('lam',f,'a')
    cnt=[0]
    def rep(t,l):   # l = original level; all refs crossing the new binder are fixed afterwards
        sub={}
        if match(p,t,l,0,sub) and len(sub)==n:
            cnt[0]+=1; r=('FN',l)
            for i in range(n): r=('app',r,rep(sub[i],l))
            return r
        if t[0]=='lam': return ('lam',rep(t[1],l+1),t[2])
        ks=kids(t); return rebuild(t,[rep(x,l) for x in ks]) if ks else t
    def fix(t,d):   # d binders below the insertion point
        if t[0]=='FN': return ('var',d,'v')
        if t[0]=='var': return ('var',t[1]+1,'v') if t[1]>=d else t
        if t[0]=='lam': return ('lam',fix(t[1],d+1),t[2])
        ks=kids(t); return rebuild(t,[fix(x,d) for x in ks]) if ks else t
    done=[0]
    def go(t,l,path_ok):
        if l==lvl:
            r=rep(t,l)
            if cnt[0]<1: return t
            done[0]=cnt[0]; return ('app',('lam',fix(r,0),'F'),f)
        if t[0]=='lam': return ('lam',go(t[1],l+1,True),t[2])
        ks=kids(t)
        if not ks: return t
        out=[]
        for x in ks: out.append(go(x,l,True) if not done[0] else x)
        return rebuild(t,out)
    return go(T,0,True),done[0]
def subs(t,l=0,path=()):
    yield t,l,path
    for i,x in enumerate(kids(t)): yield from subs(x,l+(t[0]=='lam'),path+((l,i) if t[0]=='lam' else ()) )
def uses0(t,d=0):
    if t[0]=='var': return t[1]==d
    return any(uses0(x,d+(t[0]=='lam')) for x in kids(t))
def negs():
    own=ref(5); d=datum(); A=AWARD('builder'); out2=[out('builder',100*ADA)]
    i5=(own,out('contract',100*ADA,d)); i7=(ref(7),out('staked',90*ADA,d)); c9=(ref(9),out('poster',77*ADA))
    yield context([i5,c9],out2,['thief'],A,own,d)
    yield context([i5,c9],[out('builder',99*ADA)],['poster'],A,own,d)
    yield context([i5,c9],[out('poster',100*ADA)],['poster'],AWARD('poster'),own,d)
    yield context([i5,c9],out2,['poster'],REFUND,own,d)
    yield context([i5,c9],out2,['poster'],REFUND,own,d,lo=DEADLINE)
    yield context([i5,c9],out2,['poster'],C(1,I(1)),own,d,lo=DEADLINE+1)
    yield context([i5,c9],out2,['poster'],C(0,addr('builder'),I(1)),own,d)
    yield context([i5,c9],out2,['poster'],C(2,addr('builder')),own,d)
    yield context([c9],out2,['poster'],A,own,d)
    yield context([i5,c9],out2,['poster'],A,own,None)
NEG=list(negs())
def two():
    d=datum(); A=AWARD('builder'); ins=[(ref(5),out('contract',100*ADA,d)),(ref(7),out('staked',90*ADA,d))]
    return [context(ins,[out('builder',100*ADA)],['poster'],A,ref(k),d) for k in (5,7)]
TWO=two()
B=Bz
def ok1(t,a):
    try: return uplc.evaluate(t,a)[0]==('unit',())
    except (uplc.Fail,AssertionError,IndexError): return False
def price(t):
    run=0
    for a in ctx.AWARDS:
        try:
            v,m,c,s=uplc.evaluate(t,a)
        except (uplc.Fail,AssertionError,IndexError): return None
        if v!=('unit',()): return None
        run+=m*.0577+c*.0000721
    for a in ctx.REFUNDS:
        try:
            if uplc.evaluate(t,a)[0]!=('unit',()): return None
        except uplc.Fail: return None
    if any(ok1(t,a) for a in NEG) or all(ok1(t,a) for a in TWO): return None
    return B(t)*5.5+run/12
def cands(T,mx=2):
    S=[(t,l) for t,l,_ in subs(T) if pbits_ok(t)]
    seen={}; by={}
    for t,l in S: by.setdefault(head(t),[]).append((t,l))
    for g in by.values():
        for i in range(len(g)):
            for j in range(i):
                h=[]; p=lgg(*g[i],*g[j],0,h,mx)
                if p is None or p[0]=='hole': continue
                if pbits(relv(p))<24: continue
                k=repr(keyp(p)); seen.setdefault(k,(p,len(h)))
    return list(seen.values())
def relv(p):
    if p[0]=='abs': return ('hole',0)
    ks=kids(p); return rebuild(p,[relv(x) for x in ks]) if ks else p
def keyp(p):
    if p[0] in('hole','abs'): return p
    ks=kids(p)
    return (head(p),*map(keyp,ks)) if ks else key(p)
def pbits_ok(t): return t[0] not in('var','con','builtin','error')
def selfapp(b,d=0):
    if b[0]=='app' and b[1][0]=='var' and b[2][0]=='var' and b[1][1]==b[2][1]==d: return True
    return any(selfapp(x,d+(b[0]=='lam')) for x in kids(b))
def inlines(T):
    def go(t):
        if t[0]=='app' and t[1][0]=='lam' and not selfapp(t[1][1]) and uses0(t[1][1]): yield subst(t[1][1],t[2])
        ks=kids(t)
        for i,x in enumerate(ks):
            for y in go(x): yield rebuild(t,[*ks[:i],y,*ks[i+1:]])
    yield from go(T)
def show(t,env=()):
    k=t[0]
    if k=='var': return env[len(env)-1-t[1]]
    if k=='lam':
        ns=[]; 
        while t[0]=='lam': n='v%d'%len(env); ns.append(n); env=(*env,n); t=t[1]
        return '(\\ '+' '.join(ns)+' '+show(t,env)+')'
    if k=='app':
        a=[]
        while t[0]=='app': a.insert(0,show(t[2],env)); t=t[1]
        return '['+show(t,env)+' '+' '.join(a)+']'
    if k=='force':
        n=0;u=t
        while u[0]=='force': u=u[1]; n+=1
        if u[0]=='builtin' and uplc.FORCES.get(u[1],0)==n: return '#'+u[1]
        return '(! '+show(t[1],env)+')'
    if k=='delay': return '(~ '+show(t[1],env)+')'
    if k=='builtin': return '#'+t[1]
    if k=='error': return 'error'
    if k=='case': return '(case '+show(t[1],env)+' '+' '.join(show(x,env) for x in t[2])+')'
    if k=='constr': return '(constr %d '%t[1]+' '.join(show(x,env) for x in t[2])+')'
    return {'int':lambda:str(t[2]),'bytes':lambda:'$','unit':lambda:'unit','bool':lambda:str(t[2]).lower(),'data':lambda:'(data %s)'%t[2]}[t[1]]()
def improve(T,beam=1,tlimit=50,top=80,log=True):
    t0=time.time(); best=(price(T),T); pool=[best]; seen={key(T)}; stale=0
    while time.time()-t0<tlimit:
        nxt=[]
        for pr,X in pool:
            xs=list(inlines(X)); cs=[]
            for p,n in cands(X):
                Y,c=abstract(X,p,n)
                if c>=2 or (c>=1): cs.append((B(Y),Y))
            cs.sort(key=lambda q:q[0]); xs+= [y for _,y in cs[:top]]
            for Y in xs:
                k=key(Y)
                if k in seen: continue
                seen.add(k); q=price(Y)
                if q is not None: nxt.append((q,Y))
        nxt.sort(key=lambda q:q[0]); pool=nxt[:beam]
        if not pool: break
        if pool[0][0]<best[0]-.01: best=pool[0]; stale=0
        else:
            stale+=1
            if stale>=2 or beam==1: break
        if log: print('%.0f'%pool[0][0], B(pool[0][1]), '%.0fs'%(time.time()-t0), flush=True)
    return best
if __name__=='__main__':
    sys.setrecursionlimit(100000); f=sys.argv[1]; T=uplc.parse(load(f))
    if '-x' in sys.argv:   # expand all lets first
        while True:
            for Y in inlines(T): T=Y; break
            else: break
    print('start',price(T),B(T))
    p,X=improve(T,int(sys.argv[2]) if len(sys.argv)>2 else 1)
    open(f.replace('.src','.sq.src'),'w').write(show(X)+'\n'); print(p,B(X)); print(show(X))
