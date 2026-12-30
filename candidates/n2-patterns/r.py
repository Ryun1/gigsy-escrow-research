"""Variants on ramosn's 221-byte entry (candidates/public/ramosn-221.src), names restored."""
import sys; sys.path.insert(0,"beam")
from adapos import opt
from rw import *
N=dict(op="(\\ k x (case [#unConstrData x] (\\ _ l (case l k))))",
 cred="[op (\\ c _ (case [#unConstrData c] (\\ t (case t #headList #listData))))]",
 miss="(case rest (case c (\\ o _ t [(\\ z (case [#equalsData [cred o] [cred z]] z)) (case t [s s])]) [s s]))",
 hit="(\\ _ (case c [#headList rest] v))",
 find="(\\ k v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [k (\\ key rest (case [#equalsData key v] MISS HIT))])])",
 start="[op (\\ a _ a) [cred range]]", dl="[#headList dr]", own="[op (\\ _ #headList) [find op ref false inputs]]",
 lov="[ada [#unValueData [#headList q]]]", O="(\\ j [op (\\ a q [j (case [funded LOV] pk a)])])", fb="range", sig="(case signers [find (\\ x x) pk true])",
 outs="[#tailList ins]", late="[#lessThanEqualsInteger [#unIData START] [#unIData DL]]",
 body="(case [#equalsData [cred (case (case tag OUTS LATE) (case fields [find OO] FB))] SIG] unit)")
def src(**o):
    n={**N,**o}; b=n["body"].replace("LATE",n["late"])
    for a,k in (("START","start"),("DL","dl"),("OUTS","outs"),("SIG","sig"),("FB","fb"),("OO","O"),("LOV","lov")): b=b.replace(a,n[k])
    f=n["find"].replace("MISS",n["miss"]).replace("HIT",n["hit"])
    b=n.get("funded",f"(let (funded [#lessThanEqualsInteger [ada [#unValueData OWN]]]) BODY)").replace("OWN",n["own"]).replace("BODY",b)
    b=n.get("rs","(case [#dropList 6 ins] (\\ range signers BODY))").replace("BODY",b)
    b=n.get("rd","(case [#unConstrData red] (\\ tag fields BODY))").replace("BODY",b)
    b=n.get("top","[op [op (\\ inputs ins rem (case rem (\\ red more (case more [op (\\ ref some (case some [op [op (\\ pk dr _ _ _ BODY)]]))]))))]]").replace("BODY",b)
    defs=n.get("defs",f"op {n['op']} cred {n['cred']} find {f}")
    return f"(let ({defs} ada [#lookupCoin $ $]) {b})"
def go(name,save=True,**o):
    s=src(**o)
    try: a,b=opt(uniq(named(uplc.parse(s))))
    except Exception as e: print(name,"FAIL",type(e).__name__,e); return
    print(f"{name:14} award {a[0]:.1f} bits {a[1]} rt {a[2]:.1f}",flush=True); open(f"r-{name}.src","w").write(show(a[4])+"\n")
if __name__=="__main__":
    go("orig",start="(case [#unConstrData [cred range]] (\\ _ #headList))")
    go("start")
