from g import *
H='#headList'
OPD="(\\ k x (case [#sndPair [#unConstrData x]] k))"
HIT="(\\ a b (case [#equalsData a key] [s s] (case b k)))"
SEARCH=f"(\\ key k [(\\ p [p p]) (\\ s l (case l [op {HIT}] k))])"
OUTS=f"[#unListData (case tr (\\ _ {H}))]"; INS="[#unListData ins]"
T=f"[#tailList [#unMapData [{H} [#dropList 8 tr]]]]"; I=f"(case more (\\ _ {H}))"
def ol():
    K2=f"(\\ v (case [#equalsData v [{H} ir]] error [ol (\\ m _ _ (case [#subtractInteger [#unIData m] [#unIData n]] error [search addr unit]))]))"
    K1=f"[op (\\ addr ir _ _ [search addr {K2} {OUTS}])]"
    B=f"(case {T} error [search own {K1} {INS}])"
    b=f"[op [op (\\ ins tr more (case more (\\ _ [ol (\\ own [ol (\\ n _ _ _ {B})])])))]]"
    return let(let(let(b,"search",SEARCH),"ol","(\\ k l (case l [op k]))"),"op",OPD)
def ol2():  # opt's empty rest used up by B being under one lambda less: info's own rest list order own [o] []
    K2=f"(\\ v (case [#equalsData v [{H} ir]] error [ol (\\ m _ _ (case [#subtractInteger [#unIData m] [#unIData n]] error [search addr unit]))]))"
    K1=f"[op (\\ addr ir _ _ [search addr {K2} {OUTS}])]"
    B=f"(case {T} error [search own {K1} {INS}])"
    b=f"[op [op (\\ ins tr more [op (\\ own [ol (\\ n _ _ {B})]) {I}])]]"
    return let(let(let(b,"search",SEARCH),"ol","(\\ k l (case l [op k]))"),"op",OPD)
def num():
    K2=f"(\\ v d (case [#equalsData v [{H} ir]] error (case [#subtractInteger [num d] [num opt]] error [search addr unit])))"
    K1=f"[op (\\ addr ir _ _ [search addr {K2} {OUTS}])]"
    B=f"(case {T} error [search own {K1} {INS}])"
    b=f"[op [op (\\ ins tr more [op (\\ own opt {B}) {I}])]]"
    return let(let(b,"search",SEARCH,"num","(\\ l (case l [op (\\ n _ _ [#unIData n])]))"),"op",OPD)
def vb2(num):
    S="(\\ key rest [(\\ p [p p]) (\\ s k l (case l [op (\\ a b [s s (case [#equalsData a key] k (case b [k rest]))])] k))])"
    g=(lambda x:f"[num {x}]") if num else (lambda x:f"(case {x} [op (\\ n _ _ [#unIData n])])")
    K2=f"(\\ ir v d (case [#equalsData v [{H} ir]] error (case [#subtractInteger {g('d')} {g('opt')}] error unit)))"
    K1=f"(\\ opt out _ [op search out {K2} {OUTS}])"
    b=f"[op [op (\\ ins tr more (case {T} error [op search {I} {K1} {INS}]))]]"
    return let(let(b,"search",S,*(("num",f"(\\ l {g('l')})") if num==1 and False else ()),*(("num","(\\ l (case l [op (\\ n _ _ [#unIData n])]))") if num else ())),"op",OPD)
for n,s in dict(P_ol=ol(),P_ol2=ol2(),P_num=num(),P_vb0=vb2(0),P_vb1=vb2(1)).items(): price(n,s)
