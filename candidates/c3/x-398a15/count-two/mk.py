# builds the layouts: each is u0 with whole parts replaced. .venv/bin/python mk.py ; then --check each
from pathlib import Path
D=Path(__file__).parent
J=r"(\ k x (case [#unConstrData x] (\ _ f (case f k))))"
PICK=r"(case [#unMapData [#headList [#dropList 8 T]]] (\ _ #chooseList))"
OUT=r"[#unListData (case T (\ _ #headList))]"
OUTP=r"[#unListData (case [#tailList T] %s)]"%PICK
FIN=r"(case [#subtractInteger [#unIData (case [#unConstrData %s] (\ _ #headList))] [#unIData n]] error unit)"
def main(k1,w): return r"[(\ J [J [J (\ ins T q [(\ W [(case [#tailList q] W) %s [#unListData ins]]) %s])]]) %s]"%(k1,w,J)
def W(cons,end,z="z l"): return r"[J (\ key V _ k [(\ z [z z]) (\ %s (case l [J (\ a %s)] %s))])]"%(z,cons,end)
MISS=r"(\ _ [z z])"; EQ="[#equalsData key a]"
P={}
# c1: value checked in the first hit's continuation, pick on the outputs list, end only hands over the head of k
P["c1"]=main(r"[J (\ n _ _ r _ [(\ S %s) (case r W)])]"%(FIN%(r"[S (\ v _ R (case R (\ w (case [#equalsData v w] error S)))) %s]"%OUTP)),
  W(f"(case {EQ} {MISS} (case V k))","[#headList k]"))
# q1: the hit hands over the loop, the end is a bare #headList that takes what the hit left on the stack; q2 shares [z z] between miss and hit
k2=r"(\ v _ g R r (case R (\ w (case [#equalsData v w] error [g r]))))"
k1=r"[J (\ n _ _ _ r _ %s)]"%(FIN%(f"[(case r W) {k2} {OUTP}]"))
P["q1"]=main(k1,W(f"(case {EQ} {MISS} [(case V k) [z z]])","#headList"))
P["q2"]=main(k1,W(rf"[(case {EQ} (\ g _ g) (case V k)) [z z]]","#headList"))
# q3: as q2, but the end keeps u0's work and finds w and the rest on the stack
k3=r"(\ _ _ g R r (case R [g r]))"
P["q3"]=main(r"[J (\ n _ _ _ r _ %s)]"%(FIN%(f"[(case r W) {k3} {OUT}]")),
  W(rf"[(case {EQ} (\ g _ g) (case V k)) [z z]]",rf"(\ w (case [#equalsData w (case V {PICK})] error #headList))"))
# g1: hit always goes on with r and leaves w and the rest; at the end a wrong value means "this was the input": k1 gets the old datum and our output
END=rf"(\ w (case [#equalsData w (case V {PICK})] (\ _ k [(case V k) w]) #headList))"
Wg=r"[J (\ key V _ [(\ z [z z]) (\ z l (case l [J (\ a R r (case (case %s unit R) [z z r]))] %s))])]"%(EQ,END)
P["g1"]=r"[(\ J [J [J (\ ins T q [(\ W [(case [#tailList q] W) [#unListData ins] [J (\ n _ _ o %s)]]) %s])]]) %s]"%(FIN%f"[W o n {OUT}]",Wg,J)
# u1: k is loop state; for the outputs it starts as unit, so (case k [z z]) goes on with k = the output's fields; a second hit opens a list and fails. The inputs' k is a function: handled by a second search of its own
IN=r"[(\ g (case [#unListData ins] [g g])) (\ s x t [J (\ a (case [#equalsData i a] (\ _ (case t [s s])) K1)) x])]"
OUTW=r"[J (\ key V _ [(\ z [z z]) (\ z k l (case l [J (\ a (case [#equalsData key a] (\ _ [z z k]) (case k [z z])))] (case k (\ w (case [#equalsData w (case V %s)] error #headList))))) unit %s])]"%(PICK,OUT)
P["u1"]=r"[(\ J [J [J (\ ins T q (case [#tailList q] [J (\ i D _ %s)]))]]) %s]"%(IN.replace("K1",r"(\ r (case D [J (\ n _ _ %s)]))"%(FIN%f"(case r {OUTW})")),J)
# u2: u1 with the old datum opened by a plain case
P["u2"]=P["u1"].replace(r"(\ r (case D [J (\ n _ _ ",r"(\ r ").replace(r"[#unIData n]] error unit))]))",r"[#unIData (case [#unConstrData [#headList D]] (\ _ #headList))]] error unit))")
# c2: c1, the end gives k back whole; J opens the new datum with the list's tail as a third argument
S0=r"[(\ S %s) (case r W)]"
FJ=r"(case %s [J (\ m _ _ (case [#subtractInteger [#unIData m] [#unIData n]] error unit))])"
P["c2"]=main(r"[J (\ n _ _ r _ %s)]"%(S0%(FJ%(r"[S (\ v _ R (case R (\ w (case [#equalsData v w] error S)))) %s]"%OUTP))), W(f"(case {EQ} {MISS} (case V k))","k"))
# c3: c1 with the datum opened before the third walk, its number as the third walk's k
P["c3"]=main(r"[J (\ n _ _ r _ %s)]"%(S0%(r"(case [#subtractInteger [#unIData [S (\ v _ R (case R (\ w (case [#equalsData v w] error (\ R [S (case [#unConstrData [#headList R]] (\ _ #headList))]))))) %s]] [#unIData n]] error unit)"%OUTP)), W(f"(case {EQ} {MISS} (case V k))","k"))
# c4: c2 on t1's W, which names our value once
Wt=r"[J (\ key V _ (case V (\ v _ (\ k [(\ z [z z]) (\ z l (case l [J (\ a (case %s %s [k v]))] k))]))))]"%(EQ,MISS)
P["c4"]=main(r"[J (\ n _ r _ %s)]"%(S0%(FJ%(r"[S (\ v R (case R (\ w (case [#equalsData v w] error S)))) %s]"%OUTP))), Wt)
# u3: u0, end gives the rest of the output's fields whole, opened by J (hit and miss as u0)
P["u3"]=main(r"[J (\ n _ _ r _ %s)]"%(S0%(FJ%(r"[S (\ _ _ S) %s]"%OUT))), W(f"(case {EQ} {MISS} (case V k))",rf"(case k (\ w (case [#equalsData w (case V {PICK})] error (\ x x))))"))
for n,s in P.items():
    assert s.count("(")==s.count(")") and s.count("[")==s.count("]"),n
    (D/f"{n}.src").write_text(s+"\n")
print(*P)
