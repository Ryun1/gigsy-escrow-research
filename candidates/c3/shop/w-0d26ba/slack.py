import itertools,combos,uplc,combos2
from combos import price
def slack(s):
    out=[]; o=uplc.bits
    def b(t,at=24):
        if t[0]=='con' and t[1]=='bytes': out.append(8-(at+10)%8)
        return o(t,at)
    uplc.bits=b; n=b(uplc.parse(s)); uplc.bits=o
    return n,9-out[0],n%8+1     # bits to lose before the strings, or after them, for a byte
R=[]
for x in itertools.product(('lt','le'),('tail','head'),('r','l'),('passed','named'),('early','late')):
    if not(x[2]=='l' and x[4]=='late'): R.append(('d',x,combos.build(*x)))
for x in itertools.product(('lt','le'),('tail','head'),('outer','hit'),(0,1,2,3),('r','l')):
    s=combos2.build(*x)
    if s: R.append(('split',x,s))
R=[(slack(s),price(s)[0],a,x) for a,x,s in R]
R.sort(key=lambda z:(min(z[0][1],z[0][2]),z[1]))
for z in R[:22]: print(z)
