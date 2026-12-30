"""Linked edits of c10, c11 and e1 (see inbox/Q94-w13.md). Writes candidates/w13/*.src"""
import pathlib; O=pathlib.Path("candidates/w13"); R=lambda p:" ".join(open(p).read().split())
def sub(s,*ps):
    for a,b in ps:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
c11=R("candidates/x0/base-11038.src"); e1=R("candidates/x8/e1.src")
W={}
# D: the redeemer opened with dropList. HOLE: non-empty only proves more fields than the tag, so Constr 1 [junk, winner] is an award. Refund side: needs red = Constr 1 []
for nm,chk in (("",'[#equalsData red [#headList c]]'),("UNSAFE-nocheck-","true")):
    W["UNSAFE-"+nm.replace("UNSAFE-","")+"c-dropred"]=sub(c11,("(case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w ","(case (case [#unConstrData red] #dropList) (\\ w "),("#chooseList))) (\\ _ [open","#chooseList)) (\\ _ [open"),
      ("(\\ s _ _ _ (case","(\\ s _ c _ (case"),("fields))]]])))))) range]",chk+"))]]])))) range]"))
    W["UNSAFE-"+nm.replace("UNSAFE-","")+"e-dropred"]=sub(e1,("(case [#unConstrData red] (\\ tag fields (case fields (\\ w ","(case (case [#unConstrData red] #dropList) (\\ w "),("[#constrData tag nil]","[#constrData kt nil]"),("tag))]) ))))) bnd]",chk.replace(" c]"," closed]")+"))]) ))) bnd]"))
# fields waits on the spine, tag chosen first
W["c-fields-wait"]=sub(c11,("(\\ tag fields (case tag (case fields (\\ w ","(\\ tag (case tag (\\ f (case f (\\ w "),("#chooseList))) (\\ _ [open","#chooseList)))) (\\ fields _ [open"))
W["e-u3"]=sub(e1,("poster dl nil _","poster dl _ nil"))
U=R("candidates/r2-bits/opt/UNSAFE-11022-1469.src"); K0="[#unListData (data 82d87980d87a80)]"
# free []s as material for the constant (c11): NoDatum = Constr tag u1 proves the tag, None = Constr 1 u1
sp=(("(case tag (case fields (\\ w ","(case fields (\\ w "),("#chooseList))) (\\ _ [open","#chooseList)) (\\ _ [open"),("fields))]]])))))) range]","tag))]]])))))) range]"))
W["c-nils"]=sub(c11,("\\ own opt _ ","\\ own opt nil "),(K0,"[#mkCons [#constrData tag nil] [#mkCons [#constrData 1 nil] nil]]"),*sp)
W["c-const-none"]=sub(c11,("\\ own opt _ ","\\ own opt nil "),(K0,"[#mkCons [#constrData tag nil] [#unListData (data 81d87a80)]]"),*sp)
# the same, and extra ends the payment's list, which checks extra for free; the map's rest is the verdict
W["c-extra-tail"]=sub(c11,("\\ own opt _ ","\\ own opt nil "),(K0,"[#mkCons [#constrData tag nil] [#mkCons [#constrData 1 nil] extra]]"),("(\\ _ (case [#unConstrData red]","(\\ _ rest (case [#unConstrData red]"),
  ("(case [(case [#unMapData","(case (case [#unMapData"),("(case tag (case fields (\\ w ","(case fields (\\ w extra "),("#chooseList))) (\\ _ [open [open [open (\\ s","rest)) [[open [open [open (\\ s"),("fields))]]])))))) range]","tag))]]] range])))))"))
# UNSAFE-11022 repaired
W["u-case-extra"]=sub(U,("[#constrData tag19 extra24]","[#constrData tag19 u10]"),("poster11] rest22)","poster11] (case extra24 error rest22))"))
W["u-case-tag"]=sub(U,("(case fields20 (\\ w23","(case tag19 (case fields20 (\\ w23"),("rest22)) (case [#less","rest22))) (case [#less"),("] tag19))))","] fields20))))"))
W["u-P-tag"]=sub(U,("[#constrData kt26","[#constrData tag19"),("(case [#unConstrData (case [#unConstrData w23] (\\ u25 #headList))] (\\ kt26 [search2","[[search2"),("(\\ u30 #headList))]))","(\\ u30 #headList))] (case [#unConstrData (case [#unConstrData w23] (\\ u25 #headList))] #dropList)]"))
W["u-chooselist-bnd"]=sub(U,("[#constrData tag19 extra24]","[#constrData tag19 u10]"),("poster11] rest22)","poster11] [#chooseList extra24 rest22 bnd15])"))
if __name__=="__main__":
    for k,s in W.items(): (O/f"{k}.src").write_text(s+"\n")
