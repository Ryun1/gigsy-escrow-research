"""frame A (payment inside the input search, one search called three times), every part with its alternatives; prices all combinations by hand-written rows"""
import sys, itertools; R="/Users/xxxx/auto-research/gigsy-escrow-research/"; sys.path[:0]=[R+"candidates/c3/x-c05188/fractions"]
import price
C=price.scored("escrow")
P={
"OPEN":["(\\ k x (case [#unConstrData x] (\\ _ l (case l k))))","(\\ k x (case [#sndPair [#unConstrData x]] k))"],
"FDEF":["","F [o (\\ a _ a)]"],
"FW":["[o (\\ a _ a) w]","(case [#unConstrData w] (\\ _ #headList))"],
"FE":["[o (\\ a _ a) ext]","(case [#unConstrData ext] (\\ _ #headList))"],
"AW":["[G TIN ins [#equalsData c [#headList (case [#unConstrData FW] #dropList)]]]",
      "(case [#unConstrData FW] (\\ ct hl [G TIN ins [#equalsData c [#headList [#dropList ct hl]]]]))",
      "(case (case [#unConstrData FW] #dropList) (\\ h _ [G TIN ins [#equalsData c h]]))",
      "(case [#unConstrData FW] (\\ ct hl [G TINct ins [#equalsData c [#headList hl]]]))"],
"V":["[o (\\ _ #headList) [#headList res]]","(case [#unConstrData [#headList res]] (\\ _ l (case l (\\ _ #headList))))"],
"RF":["(case t error [#lessThanEqualsInteger [#unIData FE] [#unIData [#headList d]]])",
      "(case t error [o (\\ s _ [#lessThanEqualsInteger [#unIData s] [#unIData [#headList d]]]) ext])",
      "(case t error (case d (\\ dl _ [#lessThanEqualsInteger [#unIData FE] [#unIData dl]])))"],
"OUTS":["(case tr (\\ _ #headList))","[#headList [#tailList tr]]"],
}
T="""(let (o OPEN FDEF G (\\ t d z [(\\ g (case [#unListData d] [g g])) (\\ s x r (case [t x] (case r [s s]) z))]))
 [o [o (\\ ins tr ri (case ri (\\ red inf (case inf [o (\\ ref sm _ (case sm [o [o (\\ c d _ _
   (case [#dropList 6 tr] [o [o (\\ ext cl _ sr (case (case sr [G [#equalsData c]]) (\\ reds _
     (case (case [#unConstrData red] (\\ t f (case f (\\ w e AW) RF))) unit)))
    )]]))]]))]))))]])"""
TIN="""[o (\\ j res (case [#equalsData j ref] false (case [#unMapData reds] (\\ _ [G [#equalsData
   [#constrData TAG [#mkCons w [#mkCons V [#mkCons [#constrData t e] cl]]]]] OUTS]))))]"""
rows=[]
ks=list(P)
for combo in itertools.product(*P.values()):
    m=dict(zip(ks,combo)); s=T
    if m["FDEF"]: m["FW"]="[F w]"; m["FE"]="[F ext]"
    for k in ("AW","RF"): s=s.replace(k,m[k])
    s=s.replace("TINct",TIN.replace("TAG","ct")).replace("TIN",TIN.replace("TAG","t"))
    for k in ("OPEN","FDEF","FW","FE","OUTS"): s=s.replace(k,m[k])
    s=s.replace(" V "," "+m["V"]+" ")
    r=price.price(s,C)
    if r: rows.append((round(r[2],2),r[0],round(r[1],1),r[3]*5.5+r[1],{k:P[k].index(m[k]) if m[k] in P[k] else "F" for k in ks},s))
rows.sort(key=lambda r:r[0]); seen=set()
for r in rows:
    if r[5] in seen: continue
    seen.add(r[5]); print(r[:4],r[4]) if len(seen)<14 else None
open(R+"candidates/c3/x-c05188/e-blind2/a1.src","w").write(rows[0][5]+"\n")
