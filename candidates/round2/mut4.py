"""Same mutation test on the golfed source itself."""
import sys,random; sys.path[:0]=['candidates/round2','lab']
from fuzz2 import *
s=open('candidates/round2/hand4.src').read()
C_=[("no signature","(case [isme [hd [#unListData sigs]]] error"),("no value check","(case [#equalsData [f1 [f1 own]] [f1 o]] error"),("no own-input check","(case [#equalsData [f0 purpose] [f0 own]] error")]
Q={n:s.replace(a,"(case true error") for n,a in C_}; Q["no only-contract check"]=s.replace("(case [#tailList [#unMapData [hd rest1]]] error","(case true error")
Q["no self-award check"]=s.replace("(case [isme [f0 [f0 [f0 o]]]] unit)","unit"); Q["no deadline"]=s.replace("(case [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]] unit)","unit")
Q["deadline off by one"]=s.replace("#lessThanEqualsInteger","#lessThanInteger")
R=random.Random(4); cs=[gen(R,R.choice([.2,.35,.8])) for _ in range(6000)]; t=uplc.parse(s); w=[ok(t,c) for c in cs]
for n,q in Q.items(): assert q!=s,n; m=uplc.parse(q); print(f"{n:26} caught {sum(ok(m,c)!=x for c,x in zip(cs,w))}")
