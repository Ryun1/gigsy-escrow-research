"""Q88 variants on the 11,038 template: open each output instead of comparing it whole with a built payment."""
import sys; sys.path.insert(0,"candidates/w8")
from q87 import prog,BASEBODY,SIG,AW,S0,L0,D
CRED="[#unConstrData (case [#unConstrData w] (\\ _ #headList))]"
VAL="[open (\\ _ #headList) "+S0("[open (\\ r res (case [#equalsData r own] false (constr 1 res)))]","ins")+"]"
OUTS="(case txr (\\ _ #headList))"
CONST="(data 82d87980d87a80)"
def viakt(t): return f"(case {CRED} (\\ kt {S0(t,OUTS)}))"            # kt proved 0 inside the test
def viadrop(t): return f"[{S0(t,OUTS)} (case {CRED} #dropList)]"       # key proved by dropping tag-many fields
def full(k): return prog(L0,BASEBODY(SIG,AW(f"[#equalsData {k} poster]")))
def fullv(k): return prog(L0,BASEBODY(SIG,f"(case fields (\\ w [(\\ val (case [#equalsData {k} poster] #chooseList)) {VAL}]))"))
FLDS="(case [#unConstrData o] #dropList)"                             # tag 0 always, so this is the field list
# both slots with one integer test: datum tag < script tag  <=>  datum tag 0 and script tag 1
LT=lambda d,s:f"(case [#unConstrData {d}] (\\ dt _ (case [#unConstrData {s}] (\\ st _ [#lessThanInteger dt st]))))"
out={}
# 1 mask: the output's own datum and script slots are put in the expected payment, then judged by their tags
out["q88-1-mask"]=lambda V:f"(\\ o [(\\ ds (case [#equalsData o [#constrData kt [#mkCons w [#mkCons {V} ds]]]] false (case ds (\\ d s1 {LT('d','[#headList s1]')})))) [#dropList 2 {FLDS}]])"
# 2 everything by parts, no constant and nothing built
out["q88-2-parts"]=lambda V:f"[open (\\ a r (case r (\\ v ds (case [#equalsData a w] false (case [#equalsData v {V}] false (case ds (\\ d s1 {LT('d','[#headList s1]')})))))))]"
# 3 by parts, the last two slots compared with the constant
out["q88-3-parts-const"]=lambda V:f"[open (\\ a r (case r (\\ v ds (case [#equalsData a w] false (case [#equalsData v {V}] false [#equalsData [#listData ds] {CONST}])))))]"
# 4 one comparison: script slot must equal Constr 1 (datum's fields), list closed by the datum's fields
out["q88-4-self"]=lambda V:f"(\\ o (case [#dropList 2 {FLDS}] (\\ d _ (case [#unConstrData d] (\\ _ df [#equalsData o [#constrData kt [#mkCons w [#mkCons {V} [#mkCons d [#mkCons [#constrData 1 df] df]]]]]])))))"
if __name__=="__main__":
    for n,t in out.items():
        via=viadrop if "parts" in n else viakt
        (D/f"UNSAFE-{n}-inline.src").write_text(full(via(t(VAL)))+"\n")   # value searched again for every output
        (D/f"UNSAFE-{n}.src").write_text(fullv(via(t("val")))+"\n")        # value found once and named
    # controls: 11,038's own payment with the value named, and with the key proved by dropList
    P=lambda c,V:f"[#equalsData [#constrData {c} [#mkCons w [#mkCons {V} [#unListData {CONST}]]]]]"
    (D/"UNSAFE-q88-0-control-named.src").write_text(fullv(viakt(P("kt","val")))+"\n")
    (D/"UNSAFE-q88-0-control-drop.src").write_text(full(viadrop(P("0",VAL)))+"\n")
