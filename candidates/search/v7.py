from build import *
from v4 import pads
from ctx import *
import itertools, fuzz
REAL=cost.load(uplc.ROOT/"data/intel/2026-12-27T1358-Ennyw-1193.hex")
def marker_attack(t):
    """Award whose 'winner' is some other piece of the context, paid nobody or underpaid. True = all refused."""
    own=ref(5); d=datum(); purpose=C(1,own,C(0,d)); lockout=out("contract",100*ADA,d); inp=C(0,own,lockout)
    for fake in [d,purpose,own,C(0,d),lockout,inp,value(5*ADA),value(100*ADA),C(1),h28(1),I(0),C(0,C(0,h28(9)),C(1)),B(b""),L(),C(0,L(h28(1)))]:
        for outs in ([],[out("thief",5*ADA)],[out("thief",100*ADA)],[out("thief",5*ADA),out("poster",100*ADA)]):
            for extra in ([],[I(1)]):
                c=context([(own,lockout)],outs,["poster"],C(0,fake,*extra),own,d)
                if fuzz.ok(t,c)!=fuzz.ok(REAL,c): return False
    return True
def mk(order,ffc,ffr,ffo,dl,lov,mark):
    L=(lambda e:f"[ada {e}]") if lov else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    A="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if lov else "[#lookupCoin $ $]"
    T=lambda u:(lambda e:f"[ff {e}]") if u else (lambda e:f"[f0 [f0 {e}]]")
    chk=f"(\\ z (case c (\\ _ _ (case [#equalsData {T(ffc)('[f1 h]')} {T(ffc)('z')}] z)) z))"
    find=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [{chk} (case t [s s])] (case c (\\ _ _ [f1 h]) v)))])"
    defs=dict(f0=F0,f1=F1,ff="(\\ x [f0 [f0 x]])",ada=A,find=find)
    b=" ".join(f"{n} {defs[n]}" for n in order)
    any_ff=ffc or ffr or ffo
    if dl: d="datum [f0 [f1 purpose]]"; cr="[f0 datum]"; dd="[f1 datum]"
    else: d=""; cr="[ff [f1 purpose]]" if any_ff else "[f0 [f0 [f1 purpose]]]"; dd="[f1 [f0 [f1 purpose]]]"
    E=(f"(\\ o [(case [funded {L('o')}] f1 f0) o])" if mark=="f1" else f"(\\ o (case [funded {L('o')}] {mark} [f0 o]))")
    return f"""(\\ ctx (let ({b})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers
 (let ({d} funded [#lessThanEqualsInteger {L("(case ins [find f0 [f0 purpose] ins])")}])
  (case [(case tag [#equalsData {T(ffo)(f"(case (case ins (\\ _ #tailList)) (case fields [find {E}]))")}]
     (\\ _ (case fields error [#lessThanEqualsInteger [#unIData [f0 {T(ffr)('range')}]] [#unIData {dd}]])))
   (case signers [find {ID} {cr} nil])] unit))))))))))))))))"""
if __name__=="__main__":
    rows=[]
    for ffc,ffr,ffo,dl,lov in itertools.product((0,1),repeat=5):
      for mark in (["datum"] if dl else [])+["red","f1"]:
        names=['f0','f1']+(['ff'] if ffc or ffr or ffo else [])+['ada','find']; bv=None
        for order in itertools.permutations(names):
            try:t=uplc.parse(mk(order,ffc,ffr,ffo,dl,lov,mark))
            except NameError: continue
            r=cost.score(t); v=(r['award'],r['bytes'],r['bits'],r['bits']-pads(t),round(r['steps'],1),round(r['mem']*.0577+r['cpu']*.0000721),f"ff:chk{ffc} range{ffr} out{ffo} datumlet{dl} lov{lov} mark={mark}"," ".join(order))
            if bv is None or v<bv[0]: bv=(v,mk(order,ffc,ffr,ffo,dl,lov,mark))
        rows.append(bv)
    rows.sort(); 
    for v,s in rows[:12]: print(v, "marker attack refused:",marker_attack(uplc.parse(s)))
    open(D+'/v7-best.src','w').write(rows[0][1])
    print("best-13053 marker attack refused:",marker_attack(cost.load(D+'/best-13053.src')),"| record:",marker_attack(cost.load(D+'/base.src')),"| purpose as marker:",marker_attack(uplc.parse(mk(('f0','f1','find','ada'),0,0,0,0,0,'purpose'))))
