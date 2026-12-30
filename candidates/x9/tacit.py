"""tacit.py JOB [maxbits] [seconds]: smallest tacit term for a job. Bottom-up by exact bits, terms merged when they act the same on every example.
Terms: scope variables, every PV12-free builtin the kit runs, partial application, application, case with any term as branch, constants 0 1 true false unit error,
and four fixed combinators: \\x.x  \\a _.a  \\_ b.b  \\_.TERM (TERM can't see the argument). No other lambda."""
import sys,time
sys.path[:0]=['lab/r2','lab']
import engine
from engine import D,P,BI,ARITY,FORCES,Bad,UNIT
from tx import *
# ---- values are hash-consed: id -> python object ; functions are ('B',name,args ids) ('I',) ('K1',) ('K2',) ('C',id) ('A',id) ('open',..)
OBJ=[None]; IDS={}
def ky(o):
    c=o.__class__
    if c is D: return ('D',o.key)
    if c is P: return ('P',ky(o.a),ky(o.b))
    if c is list: return ('L',*map(ky,o))
    if c is tuple and (not o or o[0].__class__ is P): return ('M',*map(ky,o))
    if c is Fn: return ('F',o.t)
    if o is UNIT: return ('U',)
    if c is engine.V: return ('V',tuple(sorted(o.items())))
    return (c.__name__,o)
class Fn:
    __slots__='t',
    def __init__(s,t): s.t=t
def mk(o):
    k=ky(o); i=IDS.get(k)
    if i is None: i=IDS[k]=len(OBJ); OBJ.append(o)
    return i
def fn(*t): return mk(Fn(t))
T=dict(i=int,b=bytes,B=bool,s=str); 
def ty(o): 
    c=o.__class__
    return 'd' if c is D else 'p' if c is P else 'l' if c is list or c is tuple else 'i' if c is int else 'b' if c is bytes else 'o' if c is bool else 's' if c is str else 'u' if o is UNIT else 'v' if c is engine.V else 'f'
SIG=dict(ifThenElse='o**',chooseUnit='u*',trace='s*',fstPair='p',sndPair='p',chooseList='l**',mkCons='*l',headList='l',tailList='l',nullList='l',chooseData='d*****',constrData='il',mapData='l',listData='l',iData='i',bData='b',
 unConstrData='d',unMapData='d',unListData='d',unIData='d',unBData='d',equalsData='dd',mkPairData='dd',mkNilData='u',mkNilPairData='u',serialiseData='d',dropList='il',lookupCoin='bbv',valueContains='vv',valueData='v',unValueData='d',
 appendByteString='bb',consByteString='ib',sliceByteString='iib',lengthOfByteString='b',indexByteString='bi',equalsByteString='bb',lessThanByteString='bb',lessThanEqualsByteString='bb',sha2_256='b',blake2b_224='b')
for n in 'add subtract multiply divide quotient remainder mod equals lessThan lessThanEquals'.split(): SIG[n+'Integer']='ii'
MEMO={}
def ap(f,x):
    if not f or not x: return 0
    k=(f,x); r=MEMO.get(k)
    if r is None:
        MEMO[k]=0
        try: r=ap_(f,x)
        except (Bad,RecursionError,OverflowError,MemoryError): r=0
        MEMO[k]=r
    return r
def ap_(f,x):
    F=OBJ[f]
    if F.__class__ is not Fn: return 0
    t=F.t; h=t[0]
    if h=='B':
        n=t[1]; a=t[2:]; s=SIG[n]
        o=OBJ[x]; w=s[len(a)]
        if w!='*' and ty(o)!=w: return 0
        a=(*a,x)
        if len(a)<len(s): return fn('B',n,*a)
        r=BI[n](*[OBJ[i] for i in a])
        return mk(r)
    if h=='I': return x
    if h=='K1': return fn('C',x)
    if h=='K2': return ID
    if h=='C': return t[1]
    if h=='open': return fn('open1',x)
    if h=='open1':           # open k x
        o=OBJ[x]
        if o.__class__ is not D or o.k!='C': return 0
        return cs(mk(list(o.v[1])),(t[1],))
    if h=='first': 
        o=OBJ[x]; return mk(o.v[1][0]) if o.__class__ is D and o.k=='C' and o.v[1] else 0
    if h=='search': return fn('search1',x)
    if h=='search1':
        o=OBJ[x]
        if o.__class__ is not D or o.k!='L': return 0
        l=o.v
        for j,e in enumerate(l):
            r=ap(t[1],mk(e))
            if not r: return 0
            c=OBJ[r]
            if c.__class__ is bool or c.__class__ is int and c in(0,1):
                if c: return HIT
                continue
            if c.__class__ in(list,tuple): return 0 if c else HIT
            return 0
        return 0
    if h=='pass': return 0
    return 0
def cs(s,bs):
    """case on value id s with branch value ids (0 = fails)"""
    if not s: return 0
    o=OBJ[s]; c=o.__class__; n=len(bs)
    if c is P:
        if n!=1: return 0
        return ap(ap(bs[0],mk(o.a)),mk(o.b))
    if c is list or c is tuple:
        if n>2: return 0
        if o: return ap(ap(bs[0],mk(o[0])),mk(o[1:]))
        return bs[1] if n>1 else 0
    if c is bool or c is int: i=int(o); return bs[i] if 0<=i<n else 0
    if o is UNIT: return bs[0] if n==1 else 0
    return 0
ID=fn('I'); HIT=ID
def search(scope,goal,maxb=70,secs=200,show=4,skip=(),only=None,verbose=True,n2=True):
    """scope {name:(bits,[ids])}; goal(vector)->label or None"""
    N=len(next(iter(scope.values()))[1]); lv={}; seen={}; hits={}; t0=time.time(); total=0; info={}
    def add(b,v,txt):
        nonlocal total
        if v in seen: return
        if not any(v): return
        seen[v]=b; total+=1; g=goal(v)
        if g is not None:
            l=hits.setdefault(g,[])
            if len(l)<show: l.append((b,txt)); verbose and print(f'  {b:3} {g}: {txt}',flush=True)
        o=[OBJ[i] for i in v if i]
        kinds={ty(x) for x in o}; L=lv.setdefault(b,([],[],[]))
        L[0].append((v,txt))
        if 'f' in kinds: L[1].append((v,txt))
        if kinds&{'l','p','i','o','u'}: L[2].append((v,txt))
    atoms=[]
    for n,(b,v) in scope.items(): atoms.append((b,tuple(v),n))
    for n in SIG:
        if n in skip or only and n not in only: continue
        atoms.append((11+4*FORCES.get(n,0),(fn('B',n),)*N,'#'+n))
    for t,b,v in (('true',11,mk(True)),('false',11,mk(False)),('unit',10,mk(UNIT)),('0',18,mk(0)),('1',18,mk(1)),('I',16,ID),('(\\a _ a)',20,fn('K1')),('(\\_ b b)',20,fn('K2'))): atoms.append((b,(v,)*N,t))
    done=0
    for b in range(10,maxb+1):
        for a in atoms:
            if a[0]==b: add(b,a[1],a[2])
        for (v,t) in lv.get(b-4,((),))[0]: add(b,tuple(fn('C',i) if i else 0 for i in v),f'(\\_ {t})')
        if (0,)*N: # a constant function whose body always fails is useless
            pass
        for fb in sorted(k for k in lv if k<=b-14):
            X=lv.get(b-4-fb)
            if not X: continue
            for fv,ft in lv[fb][1]:
                for xv,xt in X[0]: add(b,tuple([ap(f,x) for f,x in zip(fv,xv)]),f'[{ft} {xt}]')
            if time.time()-t0>secs: break
        # case s b0 : 4+1+1 ; case s b0 b1 : +1 ; error branch 4
        for sb in sorted(k for k in lv if k<=b-6-10):
            S=lv[sb][2]
            if not S: continue
            r=b-6-sb; Y=lv.get(r)
            if Y:
                for sv,st in S:
                    for yv,yt in Y[0]: add(b,tuple([cs(s,(y,)) for s,y in zip(sv,yv)]),f'(case {st} {yt})')
            r-=1
            Y=lv.get(r-4)
            if Y:
                for sv,st in S:
                    for yv,yt in Y[0]: add(b,tuple([cs(s,(0,y)) for s,y in zip(sv,yv)]),f'(case {st} error {yt})')
            if n2:
              for b0 in sorted(k for k in lv if k<=r-10):
                Z=lv.get(r-b0)
                if not Z: continue
                for sv,st in S:
                    if len({len(OBJ[s]) if OBJ[s].__class__ in(list,tuple) else OBJ[s] if OBJ[s].__class__ in(bool,int) else 0 for s in sv if s})<2 : continue
                    for yv,yt in lv[b0][0]:
                        for zv,zt in Z[0]: add(b,tuple([cs(s,(y,z)) for s,y,z in zip(sv,yv,zv)]),f'(case {st} {yt} {zt})')
                if time.time()-t0>secs: break
            if time.time()-t0>secs: break
        if time.time()-t0>secs: print(f'  stopped inside {b} bits, {total} terms'); return b-1,total,hits
        done=b
    print(f'  complete to {done} bits, {total} terms, {time.time()-t0:.0f}s'); return done,total,hits
