from build import *
from build2 import S_,DL,T5,R5,A,SND
OLD="(case [#dropList 6 tx] [O [O (\\ bnd closed _ g"; CR="(case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O (\\ own opt _ "
body=lambda a,r,t0,t1: prog(f"[(case fs {a} {r}) [(case tag {t0} {t1}) {SIG}]]")
n5=body(A,R5,"#unMapData",T5); D={}
# range opened once; each path opens the lower bound for itself
one=n5.replace("[O [O (\\ bnd closed _ g","[O (\\ low _ g").replace("error unit))]]))]]))]))))))]])","error unit))]))]]))]))))))]])")
D["r1"]=one.replace("bnd","(case [#unConstrData low] "+SND+")").replace("closed","(case [#unConstrData low] (\\ _ #tailList))")
# deadline under the tag, start in the fields' branch
D["r2"]=body(A,f"(\\ d [#lessThanInteger d [#unIData {S_}]])","#unMapData",f"(\\ _ {DL})")
# tag proved by types, path by tag instead (fields opened by the award only): redeemer's fields unproved for a refund
D["UNSAFE-r3"]=prog(f"[(case tag (case fs {A}) {R5}) [(case tag #unMapData {T5}) {SIG}]]")
# the winner's key test after the ending: tail first, map peeled in the tag's branch
D["r4"]=body(A.replace("#tailList))","(\\ t t)))"),R5,"(\\ m [#tailList [#unMapData m]])",T5)
# the purpose by second-field helper, helper named (6 uses)
N=n5.replace(SND,"N").replace("(let (W",f"(let (N {SND} W")
D["r5"]=N.replace("(case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more [O (\\ own opt _ ","(case [#unConstrData [#headList cr]] (\\ tag fs [O (\\ own opt ").replace("error unit))]]))]]))]))))))]])","error unit))]]))]])) (case cr N)])))]])")
for n,b in D.items():
    if b.count("(")!=b.count(")") or b.count("[")!=b.count("]"): print("unbalanced",n,b.count("(")-b.count(")"),b.count("[")-b.count("]"))
    open(n+".src","w").write(b)
