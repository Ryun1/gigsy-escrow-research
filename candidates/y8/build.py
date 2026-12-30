# whole programs on base-11153 for other calling protocols
B=open('../y0/base-11153.src').read().strip()
DEF="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
S="(case g [search [#equalsData poster]])"; TI="[open (\\ r res (case [#equalsData r own] false (constr 1 res)))]"
I="[search "+TI+" ins]"
PAYL="[#constrData kt [#mkCons w [#mkCons [open (\\ _ #headList) "+I+"] [#unListData (data 82d87980d87a80)]]]]"
OUT="(case txr (\\ _ #headList))"
O="[search [#equalsData "+PAYL+"] "+OUT+"]"
KEY="(case [#unConstrData [first w]] (\\ kt "+O+"))"
for x in (DEF,S,KEY): assert B.count(x)==1,x
MAPS="[#unMapData "+S+"]"
def out(name,d,s,i,o,key=None,maps=None,money=None):
    pay=PAYL.replace("[open (\\ _ #headList) "+I+"]",(money or "[open (\\ _ #headList) %s]")%i)
    k=(key or "(case [#unConstrData [first w]] (\\ kt %s))")%(o%dict(pay=pay,out=OUT))
    p=B.replace(DEF,d).replace(MAPS,(maps or "[#unMapData %s]")%s).replace(KEY,k)
    open(name+".src","w").write(p+"\n")
F="(\\ s h t (case [test h] (case t [s s]) %s))"
base=(S,I,"[search [#equalsData %(pay)s] %(out)s]")
out("p0-base",DEF,*base)
out("p1-knotfirst","(\\ test [(\\ s raw (case [#unListData raw] [s s])) "+F%"#headList"+"])",*base)
out("p2-rawtest","(\\ raw test (case [#unListData raw] [(\\ p [p p]) "+F%"#headList"+"]))","(case g (\\ sigs [search sigs [#equalsData poster]]))","[search ins "+TI+"]","[search %(out)s [#equalsData %(pay)s]]")
# loop is a list branch, the caller unwraps
U=lambda l,t,f:"(case [#unListData "+l+"] ["+f+" "+t+"])"
for n,d,f in (("p3-branch","(\\ test [(\\ p [p p]) "+F%"#headList"+"])","search"),("p4-callerknot","(\\ s test h t (case [test h] (case t [s s test]) #headList))","search search")):
    out(n,d,"(case g (\\ sigs "+U("sigs","[#equalsData poster]",f)+"))",U("ins",TI,f),U("%(out)s","[#equalsData %(pay)s]",f))
# loop on wrapped lists, caller ties the knot
out("p5-rewrap","(\\ s test raw (case [#unListData raw] (\\ h t (case [test h] [s s test [#listData t]] #headList))))","(case g [search search [#equalsData poster]])","[search search "+TI+" ins]","[search search [#equalsData %(pay)s] %(out)s]")
# equality and a projection inside, the hit returns the element
K="(\\ proj key raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [#equalsData key [proj h]] (case t [s s]) h))]))"
ID="(\\ i i)"; H2="[open (\\ _ #headList) [open (\\ _ #headList) %s]]"
open("p6-key.src","w").write(B.replace(DEF,K)
 .replace("(case "+MAPS+" ","(case g (\\ sigs rr [(\\ _ (case [#unMapData [#headList rr]] ").replace(KEY,"(case [#unConstrData [first w]] (\\ kt fs [(\\ _ [#headList fs]) [search "+ID+" "+PAYL.replace("[open (\\ _ #headList) "+I+"]",H2%"[search first own ins]")+" "+OUT+"]]))")
 .replace("fields)))) error unit))","fields)))) error unit)))) [search "+ID+" poster sigs]])")+"\n")
# a hit returns the identity (the 11,253 protocol) under this body
out("p7-id",DEF.replace("#headList","(\\ x x)"),"[#headList "+S+"]",I,base[2],key="[#headList (case [#unConstrData [first w]] (\\ kt %s))]",money="[open (\\ _ #headList) [#headList %s]]")
