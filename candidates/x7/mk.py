"""builds the x7 programs from pieces; writes NAME.src"""
import re
OPEN="(\\ k x (case (case [#unConstrData x] (\\ _ fs fs)) k))"
FIRST="[open (\\ a _ a)]"
SEARCH="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) (\\ z z)))]))"
def prog(defs, sigs="(case g [search [#equalsData poster]])", key="(case [#unConstrData [first w]] (\\ kt (case kt #headList)))",
         ref="(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] tag)",
         pay="[search [#equalsData [#constrData tag [#mkCons w [#mkCons [#headList money] [#unListData (data 82d87980d87a80)]]]]] (case txr (\\ _ #headList))]",
         ins="[search [open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _ (case [#unMapData rd] (\\ _ PAY)))])))] ins]", late=None):
    ins=ins.replace("PAY",pay)
    c=lambda x: f"(case [#equalsData {key} poster] {x})"
    if late=="ins": ins=ins[:-len(" ins]")]+" "+c("ins")+"]"; chk=lambda i:i
    elif late=="ins2": ins=ins[:-len(" ins]")]+" "+c("ins").replace(f"{key} poster",f"poster {key}")+"]"; chk=lambda i:i
    else: chk=c
    body=f"""[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _
 (case (case [#dropList 6 txr] (\\ range g (case {sigs} (\\ rd _ (case [#unConstrData red] (\\ tag fields
   (case fields (\\ w {chk(ins)}) {ref})))))))
 error unit))]]))]))))]]"""
    for n,e in reversed(defs): body=f"[(\\ {n} {body}) {e}]"
    return body+"\n"
D=[("open",OPEN)]
F=D+[("first",FIRST)]
KEY2="[#headList (case [#unConstrData CRED] #dropList)]"
CHAIN="[open [open [open (\\ start _ _ _ (case [#lessThanEqualsInteger [#unIData start] [#unIData [#headList dl]]] tag))]] range]"
INL="[open (\\ a _ a) w]"
out={}
out["base"]=prog(F+[("search",SEARCH)])
out["base-drop"]=prog(F+[("search",SEARCH)],key=KEY2.replace("CRED","[first w]"))
# A: no `first`; the refund descends by chained openings
out["a-chain"]=prog(D+[("search",SEARCH)],key="(case [#unConstrData %s] (\\ kt (case kt #headList)))"%INL,ref=CHAIN)
out["a2-chain-drop"]=prog(D+[("search",SEARCH)],key=KEY2.replace("CRED",INL),ref=CHAIN)
K1="(case [#unConstrData %s] (\\ kt (case kt #headList)))"
for l in ("ins",):
    out["b-late"]=prog(F+[("search",SEARCH)],late=l)
    out["b-late-drop"]=prog(F+[("search",SEARCH)],key=KEY2.replace("CRED","[first w]"),late=l)
    out["a-late"]=prog(D+[("search",SEARCH)],key=K1%INL,ref=CHAIN,late=l)
    out["a2-late"]=prog(D+[("search",SEARCH)],key=KEY2.replace("CRED",INL),ref=CHAIN,late=l)
if __name__=="__main__":
    for k,v in out.items(): open(k+".src","w").write(v)
