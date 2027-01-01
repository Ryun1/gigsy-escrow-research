from jobs import *
O="{open (\\ k x (case [#unConstrData x] (\\ _ l (case l k))))}"
NM=dict(o="open",G="search",ins="input",tr="open",ri="open",red="tag",inf="open",ref="input",sm="open",c="sig",d="dead",ext="dead",cl="pay",sr="sig",reds="single",t="tag",f="tag",w="pay",e="pay",j="input",res="input",h="poster",kt="wkey",zm="single",p="single")
S="(\\ _ #headList)"
GH="{search (\\ tt dd [(\\ g (case [#unListData dd] [g g])) (\\ s x r (case [tt x] (case r [s s]) #headList))])}"
GZ="{search (\\ tt dd z [(\\ g (case [#unListData dd] [g g])) (\\ s x r (case [tt x] (case r [s s]) z))])}"
def trunk(g,body): return "(let (o %s G %s) [o [o (\\ ins tr ri (case ri (\\ red inf (case inf [o (\\ ref sm _ (case sm [o [o (\\ c d _ _ (case [#dropList 6 tr] [o [o (\\ ext cl _ sr %s)]]))]]))]))))]])"%(O,g,body)
OUTS="(case tr (\\ _ #headList))"
def EX(t,V,t2="t"): return "[#equalsData [#constrData %s [#mkCons w [#mkCons {input %s} [#mkCons [#constrData %s e] cl]]]]]"%(t,V,t2)
START="[#unIData (case [#unConstrData ext] (\\ _ #headList))]"
RF="{tag (case t error {dead [#lessThanEqualsInteger %s [#unIData [#headList d]]]})}"%START
CH=lambda aw,rf=RF:"{tag (case [#unConstrData red] (\\ t f (case f (\\ w e %s) %s)))}"%(aw,rf)
IN="[G [o (\\ j res (case [#equalsData j ref] false (constr 1 res)))] ins]"
Q="{single (case [#unMapData reds] (\\ _ #chooseList))}"
P={}
P["d6b"]=("""(let (G {search (\\ tt dd (case [#unListData dd] [(\\ g [g g]) (\\ s x r (case [tt x] (case r [s s]) #headList))]))} o %s) [o [o (\\ ins tr ri (case ri (\\ red {tag (case [#unConstrData red] (\\ t f {open (\\ inf (case inf [o (\\ ref sm _ (case sm [o [o (\\ c d _ _ (case [#dropList 6 tr] [o [o (\\ ext cl _ sr
 {end (case {compare [{tag (case f (\\ w e {poster [#equalsData {wkey (case [#unConstrData {poster (case [#unConstrData w] (\\ _ #headList))}] (\\ kt {pay [G %s %s]}))}]}) {dead [#lessThanEqualsInteger %s]})}
   {single (case [{tag (case t #tailList {dead (\\ _ d)})} [#unMapData {sig (case sr [G [#equalsData c]])}]] {dead (\\ dl _ [#unIData dl])} {poster c})}]} unit)})]]))]]))]))}))})))]])"""%(O,EX("kt","[o (\\ _ #headList) %s]"%IN,"kt"),OUTS,START),NM)
SIG="(case sr [G [#equalsData c]])"
fwQ="[{single o} %s w]"%Q
P["B2"]=(trunk(GH,"{single (let (reds {sig %s}) {end (case %s unit)})}"%(SIG,CH("{poster [#equalsData c {pay [G %s %s {wkey (case [#unConstrData {poster %s}] #dropList)}]}]}"%(EX("t","[o (\\ _ #headList) %s]"%IN),OUTS,fwQ)))),NM)
P["Z1"]=(trunk(GH,"{single (case [#unMapData {sig %s}] (\\ p zm {end (case %s error unit)}))}"%(SIG,CH("{poster (case [#equalsData c {pay [G %s %s {wkey (case [#unConstrData {poster (case [#unConstrData w] (\\ _ #headList))}] #dropList)}]}] {single zm})}"%(EX("t","[o (\\ _ #headList) %s]"%IN),OUTS),"(case {dead [#lessThanEqualsInteger %s [#unIData [#headList d]]]} t)"%START))),NM)
Vd="[#headList (case res [o {single (\\ _ (case [#unMapData reds] (\\ _ #chooseList)))}])]"
P["D2"]=(trunk(GH,"{single (let (reds {sig %s}) {end (case %s unit)})}"%(SIG,CH("{poster [#equalsData c {input [G [o (\\ j res (case [#equalsData j ref] false (constr 1 {wkey (case [#unConstrData {poster (case [#unConstrData w] (\\ _ {pay [G %s %s]}))}] #dropList)})))] ins]}]}"%(EX("t",Vd),OUTS)))),NM)
P["A"]=(trunk(GZ,"{single (case {sig %s} (\\ reds _ {end (case %s unit)}))}"%(SIG,CH("{input [G [o (\\ j res (case [#equalsData j ref] false {single (case [#unMapData reds] (\\ _ {pay [G %s %s]}))}))] ins {poster [#equalsData c [#headList {wkey (case [#unConstrData {poster (case [#unConstrData w] (\\ _ #headList))}] #dropList)}]]}]}"%(EX("t","[o (\\ _ #headList) [#headList res]]"),OUTS)))),NM)
if __name__=="__main__":
    cols=list(P); T={n:table(*P[n]) for n in cols}
    print("job     "+"".join(f"{n:>22}" for n in cols)); print("         "+"".join("   bits award refund " for _ in cols))
    for j in JOBS: print(f"{j:8}"+"".join(f"{T[n][0].get(j,0):7}{T[n][1][0].get(j,0):7.1f}{T[n][1][1].get(j,0):7.1f} " for n in cols))
    print("sum     "+"".join(f"{sum(T[n][0].values())+24:7}{sum(T[n][1][0].values()):7.1f}{sum(T[n][1][1].values()):7.1f} " for n in cols))
    print("run avg ","".join(f"{(sum(T[n][1][0].values())+sum(T[n][1][1].values()))/2:22.2f}" for n in cols))
