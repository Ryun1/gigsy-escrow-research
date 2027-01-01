from build import *
SND="(\\ _ #headList)"; DL="[#unIData [#headList dl]]"
S_="(case [#unConstrData bnd] "+SND+")"; A=f"(\\ w ex (case {EQ('kt','kt','ex')} #tailList))"
R5=f"[#lessThanInteger {DL}]"; T5=f"(\\ _ [#unIData {S_}])"
D={
"n5": prog(f"[(case fs {A} {R5}) [(case tag #unMapData {T5}) {SIG}]]"),
# the whole refund test under the tag; the fields' branch hands it on
"n6": prog(f"[(case fs {A} (\\ x x)) [(case tag #unMapData (\\ _ [#lessThanInteger {DL} [#unIData {S_}]])) {SIG}]]"),
}
# deadline taken by case; #headList named; second-field helper named
D["n7"]=D["n5"].replace(DL,"[#unIData (case dl (\\ d _ d))]")
D["n8"]="(let (H #headList) "+D["n5"].replace("#headList","H")+")"
D["n9"]=D["n5"].replace("(let (W","(let (N (\\ _ #headList) W").replace("(\\ _ #headList)","N").replace("(N N W","(N (\\ _ #headList) W")
if __name__=="__main__":
    for n,b in D.items(): open(n+".src","w").write(b)
