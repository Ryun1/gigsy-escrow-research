import g
g.OK=g.OK[:60]
from g import *
from g5 import SEARCH,HIT
from g6 import OP2
NUM="[op (\\ n _ _ [#unIData n])]"
def comb(two=1,k3="[#dropList 6]",wrap=lambda x:f"(case [#tailList [#unMapData [#headList {x}]]] error unit)"):
    K2=f"(\\ v d (case [#equalsData v [#headList ir]] error (case [#subtractInteger (case d num) (case opt num)] error [search addr {k3}])))"
    K1=f"[op (\\ addr ir _ _ [search addr {K2} [#unListData outs]])]"
    B=f"[op (\\ own opt [search own {K1} [#unListData ins]]) (case more (\\ _ #headList))]"
    if two==2: tx=f"(case tr (\\ _ t2 (case t2 (\\ outs {B}))))"
    elif two==1: tx=f"(case [#tailList tr] (\\ outs {B}))"
    b=f"[op [op (\\ ins tr more {wrap(tx)})]]"
    return let(let(b,"num",NUM,"search",SEARCH),"op",OP2)
if __name__=='__main__':
    for t in (1,2): price(f"T{t}",comb(t))
