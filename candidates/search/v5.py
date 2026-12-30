from build import *
from v4 import pads
import itertools
FF="(\\ x [f0 [f0 x]])"
def mk(order,ff,lov,opt=""):
    L=(lambda e:f"[ada {e}]") if lov else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    A="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if lov else "[#lookupCoin $ $]"
    two=(lambda e:f"[ff {e}]") if ff else (lambda e:f"[f0 [f0 {e}]]")
    chk=f"(\\ z (case c (\\ _ _ (case [#equalsData {two('[f1 h]')} {two('z')}] z)) z))"
    find=f"""(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [{chk} (case t [s s])] (case c (\\ _ _ [f1 h]) h)))])"""
    defs=dict(f0=F0,f1=F1,ff=FF,ada=A,find=find)
    b=" ".join(f"{n} {defs[n]}" for n in order)
    dl="" if ff else "datum [f0 [f1 purpose]]"
    creator="[ff [f1 purpose]]" if ff else "[f0 datum]"; dead="[f1 [f0 [f1 purpose]]]" if ff else "[f1 datum]"; mark="purpose" if ff else "datum"
    return f"""(\\ ctx (let ({b})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let ({dl} funded [#lessThanEqualsInteger {L("(case ins [find f0 [f0 purpose] ins])")}])
  (case [(case tag [#equalsData [f0 {two(f"(case (case ins (\\ _ #tailList)) (case fields [find (\\ o (case [funded {L('o')}] {mark} [f0 o]))]))")}]]
     (\\ _ (case fields error [#lessThanEqualsInteger [#unIData [f0 {two('range')}]] [#unIData {dead}]])))
   (case signers [find {ID} {creator} nil])] unit))))))))))))))))"""
if __name__=="__main__":
    out=[]
    for ff in(0,1):
      for lov in(0,1):
        bv=None
        for order in itertools.permutations(['f0','f1']+(['ff'] if ff else [])+['ada','find']):
            s=mk(order,ff,lov)
            try:t=uplc.parse(s)
            except NameError: continue
            r=cost.score(t); v=(r['award'],r['bytes'],r['bits'],r['bits']-pads(t),round(r['steps'],1),round(r['mem']*.0577+r['cpu']*.0000721),f"ff{ff} lov{lov}"," ".join(order))
            if bv is None or v<bv[0]: bv=(v,s)
        out.append(bv)
    for v,s in sorted(out): print(v)
    open(D+'/v5-best.src','w').write(min(out)[1])
