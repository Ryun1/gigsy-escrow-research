"""neg.py FILE..: runs a program and the live one on made-up refunds with chosen deadlines and starts (both sides from the scored refund). Answers opened/refused."""
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent.parent/'fractions'))
import price, engine, uplc
from engine import D
ctx=price.scored('escrow'); R=[c for r in ctx for c in r][-1]
def rep(d,f):
    x=f(d)
    if x is not None: return x
    if d.k=='C': return D('C',(d.v[0],[rep(y,f) for y in d.v[1]]))
    if d.k=='L': return D('L',[rep(y,f) for y in d.v])
    if d.k=='M': return D('M',[(rep(a,f),rep(b,f)) for a,b in d.v])
    return d
rng=R.v[1][0].v[1][7]; info=R.v[1][2]; print('range',rng,'info',info)
dead=info.v[1][1].v[1][0]; start=rng.v[1][0]
def make(s,dl):
    nd=D('C',(dead.v[0],[dead.v[1][0],D('I',dl)]))
    lo=D('C',(0,[s,start.v[1][1]]))
    return rep(R,lambda x: nd if x==dead else D('C',(0,[lo,rng.v[1][1]])) if x is rng or x==rng else None)
fin=lambda n:D('C',(1,[D('I',n)]))
T=[(fin(s),d) for s,d in [(1000,999),(1000,1000),(1000,1001),(0,-1),(5,-5),(1800000000000,-1800000000000),(1800000000000,-1),(256,255),(255,256),(24,23),(23,24),(65536,65535),(2**32,2**32-1),(1,2**64),(1,2**70),(0,0),(1000,-2**70)]]+[(D('C',(0,[])),0),(D('C',(0,[])),-5),(D('C',(2,[])),0)]
fs=[engine.comp(uplc.parse(open(f).read())) for f in sys.argv[1:]]
print('start, deadline |',*[f.split('/')[-1] for f in sys.argv[1:]])
for s,d in T:
    r=[]
    for f in fs:
        try: r.append('opens' if engine.run(f,make(s,d)) is not None else 'refuses')
        except engine.Over: r.append('over')
    print(s,d,'|',*r,'' if len(set(r))==1 else '   <-- differ')
