"""gen2.py: a-form variants (the inner end is the outer loop itself) with one side named or on bytes"""
from pathlib import Path
import gen1 as g
OPT="[#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]"
Ko="[#unListData (case [#unConstrData o] (\\ _ #headList))]"
SD="(case [#unConstrData tx] (\\ _ [#dropList 8]))"
BY="[#equalsByteString [#unBData y] [#unBData k]]"
P={}
P['a-sig-b']=g.A(g.S,g.K,BY)
P['a-sig-o']="(case (case [#unConstrData (case r (\\ _ #headList))] #dropList) (\\ o _ "+g.A(g.S,Ko)+"))"
P['a-sig-ob']="(case (case [#unConstrData (case r (\\ _ #headList))] #dropList) (\\ o _ "+g.A(g.S,Ko,BY)+"))"
P['a-key-s']="(case "+SD+" (\\ s _ "+g.A(g.K,"[#unListData s]")+"))"
P['a-key-sb']="(case "+SD+" (\\ s _ "+g.A(g.K,"[#unListData s]",BY)+"))"
# the inner loop over exactly three keys unrolled: no inner knot
P['a-three']="[(\\ q "+g.W%f"[q q [q q {g.S}]]"+f") (\\ q l (case l (\\ y [(\\ t (case {g.K} [t [t [t t]]])) (\\ h k n (case [#equalsData y k] (case n h [q q]) (\\ m m)))])))]"
# one step function for every pass, `case` outside: a-form with the cell handed over by case
P['a-cell']="[(\\ q "+g.W%f"(case (case {g.S} [q q]) [q q])"+f") (\\ q y [(\\ f (case {g.K} [f f])) (\\ h k n (case [#equalsData y k] (case n [h h] (\\ m (case m [q q]))) (\\ m m)))])]"
for n,b in P.items(): g.chk(b,n); Path(n+'.src').write_text(g.H%b+"\n")
