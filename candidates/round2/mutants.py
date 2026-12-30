"""Remove or weaken one check at a time: the fuzzer must catch every one."""
import sys,random; sys.path[:0]=['candidates/round2','lab']
from fuzz2 import *
s=open('candidates/round2/solo2.src').read()
M_={"no signature":("(case [#equalsData [#headList [#unListData sigs]] [f0 datum]] error","(case false"),
"no only-contract check":("(case (case [#unMapData [#headList rest1]] (\\ _ m m)) error","(case false"),
"no own-input check":("(case [#equalsData [f0 own] [f0 purpose]] error","(case false"),
"no value check":("(case [#equalsData [f1 o] [f1 [f1 own]]] error","(case false"),
"no self-award check":("(case [#equalsData [f0 [f0 [f0 o]]] [f0 datum]] unit)","unit"),
"no deadline":("(case [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]] unit)","unit"),
"deadline off by one":("#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]]","#lessThanInteger [#unIData [f0 [f0 [f0 range]]]]")}
R=random.Random(4); cs=[gen(R,R.choice([.2,.35,.8])) for _ in range(5000)]; t=uplc.parse(s); w=[ok(t,c) for c in cs]
for n,(a,b) in M_.items():
    assert s.count(a)==1,n; b2=b+" error" if b=="(case false" else b
    if b=="(case false": q=s.replace(a,"(case true error")
    else: q=s.replace(a,b)
    try: m=uplc.parse(q)
    except Exception as e: print(n,"unparsed",e); continue
    print(f"{n:26} caught {sum(ok(m,c)!=x for c,x in zip(cs,w))}")
