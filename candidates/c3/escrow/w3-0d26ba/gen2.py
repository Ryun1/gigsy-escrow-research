"""The counter's finder (best-7775) carried over: the opener hands the loop the first field, the other fields wait."""
import gen
from gen import *
F={}
I=r"(\ k k)"
# W takes an opener and a key. A missed input leaves its fields waiting, so our input must be the first: not exact.
W1=r"(\ o key raw (case [#unListData raw] [(\ p [p p]) (\ s h t [o (\ a (case [#equalsData a key] (case t [s s]) #headList)) h])]))"
def body(sig,outs,v):
    e=f"[#constrData kt [#mkCons w [#mkCons {v} {C}]]]"
    a=rf"[#equalsData cre (case [#unConstrData c] (\ kt {outs.replace('@',e)}))]"
    return rf"(case (case [#unConstrData red] (\ tag (case [#unMapData (case u {sig})] (\ _ [O (\ w [O (\ c _ (case (case tag {a} {R}) #chooseList)) w]) (case tag red low)])))) error unit)"
F['UNSAFE-w1']=prog(low,body(f"[W {I} cre]",f"[W {I} @ {OUTS}]",r"[O (\ _ #headList) [W O own ins]]"),w=W1)
# exact: the inputs get a walker of their own in the counter's shape, W stays for the signers and outputs
Z=r"[(\ z [z z]) (\ z l (case l [O (\ a (case [#equalsData a own] (\ _ [z z]) (\ rs _ [O (\ _ #headList) [#headList rs]])))])) [#unListData ins]]"
F['z1']=prog(low,body("[W [#equalsData cre]]",f"[W [#equalsData @] {OUTS}]",Z))
# exact: every opener pushes one thing (plain items push themselves), the miss drops it; the hit is an argument
W2=r"(\ hit o key raw (case [#unListData raw] [(\ p [p p]) (\ s h t [o (\ a (case [#equalsData a key] (\ _ (case t [s s])) hit)) h])]))"
P=r"(\ k x [k x x])"; H=r"(\ _ #headList)"
F['w2']=prog(low,body(f"[W {H} {P} cre]",f"[W {H} {P} @ {OUTS}]",r"[O (\ _ #headList) [W #headList O own ins]]"),w=W2)
if __name__=="__main__":
  for n,s in F.items(): (D/f'{n}.src').write_text(s+'\n')
