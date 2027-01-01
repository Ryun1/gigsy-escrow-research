"""gen1.py: golf-derived two-of-three layouts; writes NAME.src"""
from pathlib import Path
K="[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]"
S="[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]"
H="(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r %s)))"
W="[(\\ _ unit) %s]"
P={}
# control: the 668 form
P['c668']="[(\\ z [(\\ p "+W%f"(case (case {S} p) p)"+") [z (\\ h k n y (case [#equalsData y k] [(case n [h h] (\\ _ m (case m [z h]))) y] (\\ m m)))]]) (\\ x (case "+K+" [x x]))]"
# A: outer loop closes over its element, a hit gives the rest, the inner end IS the outer loop [q q] (no lambda, no list handling)
def A(L,M,eq="[#equalsData y k]"):
    return "[(\\ q "+W%f"[q q [q q {L}]]"+f") (\\ q l (case l (\\ y [(\\ f (case {M} [f f])) (\\ h k n (case {eq} (case n [h h] [q q]) (\\ m m)))])))]"
P['a-sig']=A(S,K); P['a-key']=A(K,S)
# A2: the same, the function handed on last inside
def A2(L,M,eq="[#equalsData y k]"):
    return "[(\\ q "+W%f"[q q [q q {L}]]"+f") (\\ q l (case l (\\ y [(\\ f [(case {M} f) f]) (\\ k n h (case {eq} [(case n h (\\ _ [q q])) h] (\\ m m)))])))]"
P['a2-sig']=A2(S,K); P['a2-key']=A2(K,S)
# T: the list stays whole on the stack, head taken in the test, a hit is #tailList (11+4 bits against 16)
P['t-sig']="[(\\ z [(\\ p "+W%f"[p [p {S}]]"+") [z (\\ h k n m (case [#equalsData [#headList m] k] [(case n [h h] (\\ m [z h [#tailList m]])) m] #tailList))]]) (\\ x (case "+K+" [x x]))]"
# D: a hit is the bare builtin #listData (11 bits), one opener for every pass
P['d-sig']="[(\\ z [(\\ p "+W%("[p [p [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]]")+") (\\ d (case [#unListData d] [z (\\ h k n y (case [#equalsData y k] [(case n [h h] (\\ _ m (case m [z h]))) y] #listData))]))]) (\\ x (case "+K+" [x x]))]"
# C: what a hit does waits under the signers: c
P['c-stack']="[(\\ z [(\\ p "+f"[(case {S} p) (\\ m [(case m p) (\\ _ unit)])]"+") [z (\\ h k n y (case [#equalsData y k] [(case n [h h] (\\ _ m (case m [z h]))) y] (\\ m c [c m])))]]) (\\ x (case "+K+" [x x]))]"
# C2: the hit's continuation is the starter's parameter
P['c-arg']="[(\\ z "+f"(case {S} [z (\\ m (case m [z (\\ _ unit)]))])"+") (\\ c [(\\ x (case "+K+" [x x])) (\\ h k n y (case [#equalsData y k] [(case n [h h] (\\ _ m (case m (case "+K+" [h h])))) y] c))])]"
def chk(b,n):
    st=[]
    for i,c in enumerate(b):
        if c in "([": st.append(c)
        elif c in ")]":
            if not st or "([".index(st.pop())!=")]".index(c): print(n,"mismatch at",i,b[max(0,i-60):i+5]); return
    if st: print(n,"open",st)
for n,b in P.items(): chk(b,n); Path(n+'.src').write_text(H%b+"\n")
