# writes rv.src (tag-dropping opener) and rvg.src (general opener, tag proof by dropList): closers are filled in automatically
import re
def bal(s):
    st=[];out=[]
    for c in s:
        if c in "([": st.append(c)
        elif c in ")]":
            assert st and {"(":")","[":"]"}[st[-1]]==c,(c,"".join(out)[-80:]); st.pop()
        out.append(c)
    return "".join(out)+"".join({"(":")","[":"]"}[c] for c in reversed(st))
HL=r"(\ _ #headList)"
def prog(D):
    op=r"(\ k x (case (case [#unConstrData x] #dropList) k))" if D else r"(\ k x (case [#unConstrData x] (\ _ fs (case fs k))))"
    head=(r"(\ ins txr cr (case cr (\ red more "+
      (r"(case [#unConstrData [#headList more]] (\ _ pf (case pf (\ own opt (case opt [open (\ d _ _ (case [#unConstrData d] (\ _ df (case df (\ poster dl " if D
       else r"(case more [open (\ own opt _ (case opt [open [open (\ poster dl _ _ "))
    pay=(r"[search [#equalsData [#constrData tag [#mkCons w [#mkCons [search [open (\ r res (case [#equalsData r own] false (constr 1 "+HL+r" [#headList res])))] ins] [#mkCons [#constrData tag extra] closed]]]]] (case txr "+HL+")")
    cred=r"(case [#unConstrData w] "+HL+")"
    if D: aw=pay+r" (\ key _ (case [#equalsData key poster] rest)) "+cred+"]"
    else: aw=pay+r" (\ key _ (case [#equalsData key poster] rest)) "+cred+"]"
    ref=r"(case [#lessThanEqualsInteger [#unIData (case [#unConstrData bnd] "+HL+r")] [#unIData [#headList dl]]] tag)"
    body=(r"(case [#dropList 6 txr] (\ range G (case G (\ sg mr (case [search [#equalsData poster] sg [open (\ bnd closed _ (case [#unMapData [#headList mr]] (\ _ rest (case [#unConstrData red] (\ tag fields (case fields (\ w extra "+aw+") "+ref+"))))))] range] error unit)")
    return r"(let (open "+op+r" search (\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) open))]))) [open [open "+head+body
open("rv.src","w").write(bal(prog(True))+"\n"); open("UNSAFE-rvg.src","w").write(bal(prog(False))+"\n")
