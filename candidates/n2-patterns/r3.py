"""Merges tried on ramosn's base (each on top of r2.lov where L=1)."""
from r2 import *
from r import src
V={}
# one nullary self-call shared by both miss branches
V["share-self"]=src(miss="[(\\ y (case rest (case c (\\ o _ t [(\\ z (case [#equalsData [cred o] [cred z]] z)) (case t y)]) y))) [s s]]")
# own output is the refund fallback and the payout test opens it per output (no funded let)
V["own-let"]=src(funded="(let (own OWN) BODY)",own="[find op ref false inputs]",fb="own",O="(\\ j [op (\\ a q [j (case [#lessThanEqualsInteger [ada [#unValueData [op (\\ _ #headList) own]]] LOV] pk a)])])")
# datum opened by one level, key and deadline read where used
V["datum-1"]=src(top="[op [op (\\ inputs ins rem (case rem (\\ red more (case more [op (\\ ref some (case some [op (\\ datum _ _ [op (\\ pk dr BODY) datum])]))]))))]]")
# inner bound of the range handed over by the opener
V["range-op"]=src(rs="(case [#dropList 6 ins] [op [op (\\ ext _ _ signers BODY)]])",start="[op (\\ a _ a) ext]",fb="ref")
V["lov+own-let"]=lov(3,funded="(let (own [find op ref false inputs]) BODY)",fb="own",O="(\\ j [op (\\ a q [j (case [#lessThanEqualsInteger [op (\\ _ lov) own] [lov q]] pk a)])])")
V["lov+snd"]=lov(3,op="(\\ k x (case [#sndPair [#unConstrData x]] k))")
V["snd"]=src(op="(\\ k x (case [#sndPair [#unConstrData x]] k))")
for n,s in V.items():
    show1(n,s)
