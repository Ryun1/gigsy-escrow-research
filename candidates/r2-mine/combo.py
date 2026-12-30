"""combo.py: every mix of the cheap parts from all entries, on three dispatch skeletons."""
import itertools,sys; sys.path.insert(0,'lab')
import uplc,cost
def build(base,hd,f1,lov,dat,knot,mark,order,let_):
    H="hd" if hd else "#headList"
    F0=f"f0 (\\ x (case [#unConstrData x] (\\ _ {H})))"
    F1={"tail":f"f1 (\\ x [{H} (case [#unConstrData x] (\\ _ #tailList))])","case":f"f1 (\\ x (case [#unConstrData x] (\\ _ f (case f (\\ _ {H})))))"}[f1]
    DIF="(case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)"
    re_=base!="217"; ps="k raw _ v c" if re_ else "k v c raw _"
    HIT="(case c [f1 h] v)"
    KN={"w":f"[(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {DIF}) (case t [s s])] {HIT}))]",
        "flip":f"(case [#unListData raw] [(\\ w [w w]) (\\ s h t (case [#equalsData [k h] v] [(\\ z {DIF}) (case t [s s])] {HIT}))])",
        "ew":f"[(\\ s [s s [#unListData raw]]) (\\ s l (case l (\\ h t (case [#equalsData [k h] v] [(\\ z {DIF}) [s s t]] {HIT}))))]",
        "letz":f"[(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] (let (z (case t [s s])) {DIF}) {HIT}))]"}[knot]
    FI=f"find (\\ {ps} {KN})"
    call=(lambda l,k,v,c: f"[(case {l} [find {k}]) {v} {c}]") if re_ else (lambda l,k,v,c: f"(case {l} [find {k} {v} {c}])")
    AD="ada [#lookupCoin $ $]" if lov!="fn" else "ada (\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"
    L=(lambda x:f"[ada [#unValueData [f1 {x}]]]") if lov!="fn" else (lambda x:f"[ada {x}]")
    D={"let":"datum","inline":"[f0 [f1 purpose]]","outer":"[f0 d]"}[dat]
    dl={"let":"datum [f0 [f1 purpose]]","inline":"","outer":"d [f1 purpose]"}[dat]
    M={"datum":"datum" if dat=="let" else "d" if dat=="outer" else "red","red":"red","ctx":"ctx"}[mark]
    own=call("ins","f0","[f0 purpose]","false"); sg=call("signers","(\\ x x)",f"[f0 {D}]","true")
    fd=f"funded [#lessThanEqualsInteger {L(own)}]"
    OUTS="(case ins (\\ _ #tailList))"; FK=f"[find (\\ o (case [funded {L('o')}] {M} [f0 o]))]"
    LE=lambda a:f"[#lessThanEqualsInteger [#unIData {a}] [#unIData [f1 {D}]]]"
    if base=="217": fin=f"(case [#equalsData [f0 [f0 (case (case tag {OUTS} {LE('[f0 [f0 [f0 range]]]')}) (case fields {FK} purpose))]] {sg}] unit)"
    if base=="op-err": fin=f"(case [(case tag #equalsData (\\ _ x {LE('x')})) {sg} [f0 [f0 (case fields (case {OUTS} {FK}) (case tag error [f0 range]))]]] unit)"
    if base=="op-err2": fin=f"(case [(case tag #equalsData (\\ x _ {LE('x')})) [f0 [f0 (case fields (case {OUTS} {FK}) (case tag error [f0 range]))]] {sg}] unit)"
    if base=="op-f0": fin=f"(case [(case tag (\\ x [#equalsData [f0 x]]) (\\ x _ {LE('x')})) [f0 (case fields (case {OUTS} {FK}) [f0 [f0 range]])] {sg}] unit)"
    top=[F0,F1,FI]; 
    if lov!="late": top.append(AD)
    if order: top=[*top[:2],*top[2:][::-1]]
    if hd: top=["hd #headList",*top]
    inner=" ".join(x for x in ([AD] if lov=="late" else [])+([dl,fd] if let_==0 else [fd,dl]))
    return (f"(\\ ctx (let ({' '.join(top)}) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil "
      f"(case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers (let ({inner}) {fin}))))))))))))))))")
if __name__=="__main__":
    R=[]
    for o in itertools.product(("217","op-err","op-err2","op-f0"),(0,1),("tail","case"),("let","fn","late"),("let","inline","outer"),("w","flip","ew"),("datum","red"),(0,1),(0,1)):
        s=build(*o); d=s.count("(")-s.count(")"); s=s[:d] if d<0 else s+")"*d
        t=uplc.parse(s)
        r=cost.score(t); R.append((r["award"],r["bits"],r["steps"],o,s))
    R.sort(key=lambda x:x[:3]); print(len(R),"built")
    for b in ("217","op-err","op-err2","op-f0"):
        for r in [x for x in R if x[3][0]==b][:4]: print(r[0],r[1],round(r[2]),r[3])
    open("combo-best.src","w").write(R[0][4]+"\n")
