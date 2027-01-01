"""attack.py FILE.hex..: ledger-possible shapes the judge doesn't try, each answer compared with the organiser's contract; also the budget"""
import sys,json,itertools,random
R='/Users/xxxx/auto-research/gigsy-escrow-research/'; sys.path[:0]=[R+'lab',R+'lab/r2',R+'lab/c3']
import engine; from engine import D,uncbor; from c3 import C,I,B,L,M
d=json.load(open(R+'lab/c3/work/shop.json')); base=uncbor(bytes.fromhex([r for r in d['rows'] if r['scored']][0]['runs'][0]))
tx,_,info=base.v[1]; ref=info.v[1][0]; f0=tx.v[1]; none=C(1); some=lambda x:C(0,x)
k=lambda n:B(bytes([n])*28)
def addr(c,s=None): return C(0,c,none if s is None else some(s))
ks=[addr(C(0,k(1))),addr(C(0,k(1)),C(0,C(0,k(2)))),addr(C(0,k(1)),C(0,C(1,k(2)))),addr(C(0,k(1)),C(1,I(5),I(6),I(7))),addr(C(1,k(1))),addr(C(1,k(1)),C(0,C(0,k(2))))]
def val(n,toks=0,names=1): return M((B(b''),M((B(b''),I(n)))),*[(B(i.to_bytes(28,'big')),M(*[(B(j.to_bytes(2,'big') if j else b''),I(1+j)) for j in range(names)])) for i in range(1,toks+1)])
def out(a,v,dt=None,s=None): return C(0,a,v,dt or C(0),none if s is None else some(k(s)))
def ctx(outs,datum,red=I(0),reds=None,inf=None):
    g=list(f0); g[2]=L(*outs); own=C(1,ref); g[9]=M(*(reds if reds is not None else [(own,red)])); return C(0,D('C',(0,g)),red,inf or C(1,ref,datum if datum.k=='C' and datum is NOD else some(datum)))
NOD=none
def cases():
    prices=[-10**30,-1,0,1,999999,10**6,5*10**6,45*10**15,2**64,2**127,2**200]; am=[10**6-1,10**6,5*10**6,45*10**15]
    for s in ks:
        for p in prices:
            dt=C(0,s,I(p))
            for a in ks:
                for n in am: yield 'one output',ctx([out(a,val(n))],dt)
            yield 'no outputs',ctx([],dt)
            for n in am: yield 'small then enough',ctx([out(s,val(10**6-1)),out(ks[0],val(3)),out(s,val(n,3,2),C(2,dt),9)],dt); yield 'enough first',ctx([out(s,val(n)),out(ks[4],val(7))],dt); yield 'split payment',ctx([out(s,val(n//2)),out(s,val(n-n//2))],dt)
    s=ks[1]; dt=C(0,s,I(5*10**6)); ok=[out(s,val(5*10**6))]; own=C(1,ref); r2=C(1,C(0,B(b'\x07'*32),I(1)))
    for red in [I(0),B(b''),L(),M(),C(0),C(1),C(5,dt),dt,some(dt),L(dt,dt),M((dt,dt)),L(some(dt)),C(1,ref,some(dt)),s]:
        yield 'redeemers',ctx(ok,dt,red)
        for o in [r2,C(0,k(3)),C(2,C(1,k(3))),C(3,I(0),C(0,C(1,k(3)),none)),C(4,C(1,C(1,k(3)))),C(5,I(0),C(0,I(1),s,C(6)))]:
            yield 'two run',ctx(ok,dt,red,[(own,red),(o,I(0))]); yield 'two run',ctx(ok,dt,red,[(o,dt),(own,red)]); yield 'three run',ctx(ok,dt,red,[(o,dt),(own,red),(r2,red)])
        yield 'no datum',ctx(ok,NOD,red)
        for i in [C(0,k(3)),C(2,C(1,k(3))),C(3,I(0),C(0,C(1,k(3)),none)),C(3,I(1),C(9,C(1,k(3)),C(0,C(1,k(3))))),C(4,C(1,C(1,k(3)))),C(4,C(0,C(1,k(3)))),C(5,I(0),C(0,I(1),s,C(0,none,M(),none)))]:
            yield 'other purpose',ctx(ok,dt,red,[(C(*[i.v[0]],*i.v[1]),red)],i)
    rnd=random.Random(1)
    for _ in range(3000):
        s=rnd.choice(ks); p=rnd.choice([0,1,2,3,-1]); yield 'random',ctx([out(rnd.choice(ks),val(rnd.choice([1,2,3]),rnd.randrange(3),1+rnd.randrange(2))) for _ in range(rnd.randrange(6))],C(0,s,I(p)))
def big():
    s=ks[1]; dt=C(0,s,I(5*10**6))
    yield '200 outputs, 100 tokens each, none enough but the last',ctx([out(s,val(10**6,1,100))]*200+[out(s,val(5*10**6))],dt)
    yield '8 payments, 100 policies each, last pays',ctx([out(s,val(10**6,100))]*7+[out(s,val(5*10**6,100))],dt)
    s=ks[1]; dt=C(0,s,I(5*10**6))
    yield '250 outputs, last pays',ctx([out(ks[0],val(10**6))]*250+[out(s,val(5*10**6))],dt)
    yield '200 small payments to the seller, last pays',ctx([out(s,val(10**6))]*200+[out(s,val(5*10**6))],dt)
    yield '3 payments, 1500 tokens each, last pays',ctx([out(s,val(10**6,1,1500))]*2+[out(s,val(5*10**6,1,1500))],dt)
    yield '3 payments, 130 policies each, last pays',ctx([out(s,val(10**6,130))]*2+[out(s,val(5*10**6,130))],dt)
P=[engine.Program(x) for x in [R+'lab/c3/work/shop.ref.hex',*sys.argv[1:]]]
def run(p,c):
    try: return engine.run(p.f,c)
    except engine.Over: return 'OVER'
cs=list(cases()); t={}
for w,c in cs:
    rs=[run(p,c) for p in P]; yes=[r is not None and r!='OVER' for r in rs]; x=t.setdefault(w,[0,0]+[0]*(len(P)-1)); x[0]+=1; x[1]+=yes[0]
    for i,y in enumerate(yes[1:]): x[2+i]+= y!=yes[0]
for w,x in t.items(): print(f'{w}: {x[0]} cases, reference allows {x[1]}, different: {x[2:]}')
for w,c in big():
    for p in P: r=run(p,c); print(w,'|',p.name, r if r in (None,'OVER') else '%d mem %d cpu'%engine.units(r))
