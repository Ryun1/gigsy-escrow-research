"""mut.py START.src SECONDS SLACK OUTDIR: walks over single edits of a program. Keeps every program that answers like the reference on the quick tests
and is at most SLACK bits (time counted as bits) dearer than the best, cheapest first."""
import sys, time, heapq, random, math
sys.path[:0]=['lab/r2','lab']
import engine, gen, uplc
from pathlib import Path
cfg=gen.load_config('round2'); ref=gen.reference(cfg)
import price
aw,rf=price.contexts(cfg); AW=[c for r in aw for c in r]; RF=[c for r in rf for c in r]
sys.setrecursionlimit(100000)
cnt=[0]
def named(t,env):
    k=t[0]
    if k=='var': return ('v',env[len(env)-1-t[1]])
    if k=='lam': cnt[0]+=1; n=f"x{cnt[0]}"; return ('l',n,named(t[1],env+(n,)))
    if k=='app': return ('a',named(t[1],env),named(t[2],env))
    if k=='force': 
        u=t
        while u[0]=='force': u=u[1]
        if u[0]=='builtin': return ('b',t)
        return ('f',named(t[1],env))
    if k=='builtin': return ('b',t)
    if k=='delay': return ('y',named(t[1],env))
    if k=='case': return ('k',named(t[1],env),*[named(b,env) for b in t[2]])
    if k=='con': return ('c',t)
    if k=='error': return ('e',)
    raise Exception(k)
class Scope(Exception): pass
def back(t,env):
    k=t[0]
    if k=='v':
        for i in range(len(env)-1,-1,-1):
            if env[i]==t[1]: return ('var',len(env)-1-i,t[1])
        raise Scope
    if k=='l': return ('lam',back(t[2],env+(t[1],)),t[1])
    if k=='a': return ('app',back(t[1],env),back(t[2],env))
    if k in 'bc': return t[1]
    if k=='f': return ('force',back(t[1],env))
    if k=='y': return ('delay',back(t[1],env))
    if k=='k': return ('case',back(t[1],env),[back(b,env) for b in t[2:]])
    return ('error',)
def kids(t):
    k=t[0]
    return {'l':[2],'a':[1,2],'f':[1],'y':[1]}.get(k) or (list(range(1,len(t))) if k=='k' else [])
def nodes(t,env=(),path=()):
    yield path,t,env
    for i in kids(t): yield from nodes(t[i],env+((t[1],) if t[0]=='l' else ()),path+(i,))
def put(t,path,x):
    if not path: return x
    i=path[0]; return t[:i]+(put(t[i],path[1:],x),)+t[i+1:]
def free(t,b=frozenset()):
    k=t[0]
    if k=='v': return frozenset() if t[1] in b else frozenset([t[1]])
    r=frozenset(); bb=b|{t[1]} if k=='l' else b
    for i in kids(t): r|=free(t[i],bb)
    return r
def fb(n):
    t=('builtin',n)
    for _ in range(uplc.FORCES.get(n,0)): t=('force',t)
    return ('b',t)
ATOMS=[fb(n) for n in ('headList','tailList','mkCons','dropList','unListData','unConstrData','listData','constrData','sndPair','fstPair','equalsData','nullList','unMapData')]
ATOMS+=[('c',('con','int',0)),('c',('con','int',1)),('c',('con','int',2)),('c',('con','unit',())),('c',('con','bool',True)),('c',('con','bool',False)),('e',)]
# tests
S=gen.suites(cfg); T=[]
for s in S:
    for i in range(s.quick):
        c=s.case(i)
        if c.legal: T.append(c.runs())
random.Random(1).shuffle(T); W=[ref.answer(r)==1 for r in T]
ORD=list(range(len(T)))
print(len(T),'tests',sum(W),'allowed',flush=True)
engine.LIMIT[0]=3000*100*engine.MEM
def ans(f,runs):
    for c in runs:
        try:
            if engine.run(f,c) is None: return False
        except (engine.Over,RecursionError): return False
        except Exception: return False
    return True
def cost(t,lim):
    """(smooth bits, real award) or None"""
    u=back(t,()); b=uplc.bits(u)
    if b>lim: return None
    f=engine.comp(u); x=0
    for c in AW:
        try: r=engine.run(f,c)
        except Exception: return None
        if r is None: return None
        x+=(r>>60)*.0577+(r&engine.MEM-1)*.0000721
    x/=len(AW)
    if b+x/5.5>lim: return None
    return b+x/5.5, uplc.size(u)*44+x, f, u
def good(f):
    for c in RF:
        try:
            if engine.run(f,c) is None: return False
        except Exception: return False
    for j,i in enumerate(ORD):
        if ans(f,T[i])!=W[i]:
            if j>40: ORD.pop(j); ORD.insert(0,i)
            return False
    return True
def show(t):
    k=t[0]
    if k=='v': return t[1]
    if k=='l': return f"(\\ {t[1]} {show(t[2])})"
    if k=='a':
        a=[];u=t
        while u[0]=='a': a.append(show(u[2])); u=u[1]
        return "["+" ".join([show(u)]+a[::-1])+"]"
    if k=='b':
        u=t[1]
        while u[0]=='force': u=u[1]
        return "#"+u[1]
    if k=='c':
        ty,v=t[1][1],t[1][2]
        return {'int':lambda:str(v),'unit':lambda:'unit','bool':lambda:'true' if v else 'false','data':lambda:f"(data {v})",'bytes':lambda:'$'}[ty]()
    if k=='k': return "(case "+" ".join(map(show,t[1:]))+")"
    if k=='f': return f"(! {show(t[1])})"
    if k=='y': return f"(~ {show(t[1])})"
    return "error"
def key(t):
    return repr(strip(back(t,())))
def strip(u):
    if u[0]=='var': return u[1]
    if u[0]=='lam': return ('l',strip(u[1]))
    if u[0]=='case': return ('k',strip(u[1]),*map(strip,u[2]))
    if u[0] in('app','force','delay'): return (u[0],*map(strip,u[1:]))
    return u
def edits(t):
    N=list(nodes(t)); subs={}
    for p,x,e in N: subs.setdefault(repr(x),(x,free(x)))
    subs=list(subs.values())+[(a,frozenset()) for a in ATOMS]
    for p,x,e in N:
        es=set(e); xr=repr(x)
        for v in e:
            if x!=('v',v): yield put(t,p,('v',v))
        for s,fr in subs:
            if s[0]!='v' and fr<=es and s!=x: yield put(t,p,s)
        # structural: swap args, drop or add small wrappers, inline, let out
        if x[0]=='a':
            yield put(t,p,('a',x[2],x[1]))
            if x[1][0]=='l':            # let: inline
                def sub(y):
                    if y==('v',x[1][1]): return x[2]
                    return tuple(sub(z) if i in kids(y) else z for i,z in enumerate(y))
                yield put(t,p,sub(x[1][2]))
                if x[1][2][0]=='a': yield put(t,p,('a',('a',x[1],x[2])[0] and x[1][2][1],x[1][2][2])) if x[1][1] not in free(x[1][2]) else t
        if x[0]=='k' and len(x)==4: yield put(t,p,('k',x[1],x[3],x[2]))
        if x[0]=='k' and len(x)==3 and x[2][0]=='l' and x[2][2][0]=='l':
            for w in ('headList','tailList'):
                yield put(t,p,('k',('a',fb(w),x[1]),x[2]))
            yield put(t,p,('k',x[1],('l',x[2][2][1],('l',x[2][1],x[2][2][2]))))
        for w in ATOMS[:2]: 
            if x[0] in 'va': yield put(t,p,('a',w,x))
import signal
class Slow(Exception): pass
def alarm(*a): raise Slow
signal.signal(signal.SIGALRM,alarm)
def main():
    st=named(uplc.parse(open(sys.argv[1]).read()),()); secs=float(sys.argv[2]); slack=float(sys.argv[3]); out=Path(sys.argv[4]); out.mkdir(exist_ok=True)
    c=cost(st,1e9); assert c and good(c[2]); best=c[0]; bestr=c[1]; print('start',c[:2],flush=True)
    seen={key(st)}; q=[(c[0],0,st)]; n=0; tried=0; kept=0; t0=time.time()
    while q and time.time()-t0<secs:
        s,_,t=heapq.heappop(q)
        if s>best+slack: continue
        for u in edits(t):
            if time.time()-t0>secs: break
            tried+=1
            signal.setitimer(signal.ITIMER_REAL,0.5)
            try: c=cost(u,best+slack)
            except Exception: continue
            finally: signal.setitimer(signal.ITIMER_REAL,0)
            if not c: continue
            k=key(u)
            if k in seen: continue
            seen.add(k)
            if not good(c[2]): continue
            n+=1; kept+=1; heapq.heappush(q,(c[0],n,u))
            if c[0]<best-1e-6 or c[1]<bestr-1e-6:
                best=min(best,c[0]); bestr=min(bestr,c[1]); f=out/f"m{math.ceil(c[1])}-{n}.src"; f.write_text(show(u)+"\n"); print(f"{time.time()-t0:.0f}s award {c[1]:.1f} smooth {c[0]:.1f} tried {tried} -> {f.name}",flush=True)
        print(f"  {time.time()-t0:.0f}s expanded {s:.1f}, tried {tried}, equal programs {kept}, queue {len(q)}",flush=True)
main()
