"""combox.py: hybrids that check the winner's whole credential (exact), every mix of the cheap parts."""
import itertools,sys; sys.path.insert(0,'lab')
import uplc,cost
SW="[find (\\ o (case [funded %s] %s [f0 o]))]"
def build(wr,hd,f1,lov,dat,mark,order,let_,sfirst):
    H="hd" if hd else "#headList"
    F0=f"f0 (\\ x (case [#unConstrData x] (\\ _ {H})))"
    F1={"tail":f"f1 (\\ x [{H} (case [#unConstrData x] (\\ _ #tailList))])","case":f"f1 (\\ x (case [#unConstrData x] (\\ _ f (case f (\\ _ {H})))))"}[f1]
    FI="find (\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)) (case t [s s])] (case c [f1 h] v)))])"
    AD="ada [#lookupCoin $ $]" if lov!="fn" else "ada (\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"
    L=(lambda x:f"[ada [#unValueData [f1 {x}]]]") if lov!="fn" else (lambda x:f"[ada {x}]")
    D="datum" if dat=="let" else "[f0 [f1 purpose]]"
    sg=f"(case signers [find (\\ x x) [f0 {D}] true])"
    fd=f"funded [#lessThanEqualsInteger {L('(case ins [find f0 [f0 purpose] false])')}]"
    LE=f"[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 {D}]]]"
    SEL=f"(case (case tag (case ins (\\ _ #tailList)) {LE}) (case fields {SW%(L('o'),mark)} purpose))"
    A,Bs={"cons":(f"[f0 {SEL}]",f"[#constrData zero [#mkCons {sg} nil]]"),
        "constag":(f"[f0 {SEL}]",f"[#constrData tag [#mkCons {sg} nil]]"),
        "list":(f"(case [#unConstrData [f0 {SEL}]] (\\ kind (case kind {H} #listData)))",sg),
        "drop":(f"(case (case [#unConstrData [f0 {SEL}]] #dropList) (\\ h _ h) red)",sg)}[wr]
    fin=f"(case [#equalsData {Bs if sfirst else A} {A if sfirst else Bs}] unit)"
    top=[F0,F1,FI]
    if lov!="late": top.insert([3,2,0][order] if lov!="fn" else [3,2,2][order],AD)
    if hd: top=["hd #headList",*top]
    inner=" ".join(x for x in ([AD] if lov=="late" else [])+([f"datum {D}"*0+("datum [f0 [f1 purpose]]" if dat=="let" else ""),fd][::(1 if let_==0 else -1)]))
    return (f"(\\ ctx (let ({' '.join(top)}) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil "
      f"(case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers (let ({inner}) {fin}))))))))))))))))")
if __name__=="__main__":
    R=[]
    for o in itertools.product(("cons","constag","list","drop"),(0,1),("tail","case"),("let","fn","late"),("let","inline"),("datum","red"),(0,1,2),(0,1),(0,1)):
        if o[5]=="datum" and (o[0] in("cons","constag") or o[4]=="inline"): continue   # datum marker is only safe where a bare byte string is opened
        s=build(*o); d=s.count("(")-s.count(")"); s=s[:d] if d<0 else s+")"*d
        t=uplc.parse(s); r=cost.score(t); R.append((r["award"],r["bits"],r["steps"],o,s))
    R.sort(key=lambda x:x[:3]); print(len(R),"built")
    for b in ("cons","constag","list","drop"):
        for r in [x for x in R if x[3][0]==b][:4]: print(r[0],r[1],round(r[2],1),r[3])
        open(f"exact-{b}-best.src","w").write([x for x in R if x[3][0]==b][0][4]+"\n")
