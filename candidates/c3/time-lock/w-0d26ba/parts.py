"""parts.py: the bits of each part of best-4996.src, holes counted as 4 and taken off again."""
import sys
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import uplc
def bits(t):
    k=t[0]
    if k=="var": return 12
    if k in("lam","force","delay"): return 4+bits(t[1])
    if k=="app": return 4+bits(t[1])+bits(t[2])
    if k=="builtin": return 11
    if k=="case": return 5+bits(t[1])+sum(1+bits(b) for b in t[2])
    if k=="error": return 4
    return {"int":18,"unit":10}[t[1]]
E=["c","g","tx","r4","owner","r9","s","range","x","r"]
rows=[("open the context","(case (case [#unConstrData c] #dropList) (\\ tx r4 error))",4),
("the helper g","(\\ p [#unConstrData (case p (\\ _ #headList))])",0),
("purpose, option, datum","(case (case [g (case [g r4] (\\ _ g))] #dropList) (\\ owner r9 error))",4),
("transaction fields from 7","(case [#unConstrData tx] (\\ _ [#dropList 7]))",0),
("start as a number","[#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))]",0),
("opens as a number","[#unIData [#headList r9]]",0),
("comparison and its case","(case [#lessThanInteger error error] error)",12),
("signers taken out","[#unListData (case error (\\ range #headList))]",4),
("start of the search","[(\\ s [(case error s) s]) error]",8),
("the search","(\\ x r s (case [#equalsData x owner] [(case r s) s] unit))",0)]
t=0
for n,s,less in rows:
    ts=uplc.tokens(s); b=bits(uplc.conv(uplc.read(ts),E))-less; t+=b; print(f"{b:4} {b*5.5:6.0f}  {n}")
print(t+36,"with version 24, outer lambda 4, helper's binding 8")
