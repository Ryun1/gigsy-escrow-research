"""Repairs of UNSAFE-w1, and s8 with the counter's finder. A missed input leaves its fields on the stack, a missed plain item nothing."""
from gen import *
from gen2 import body, W1, I
F={}
CONST=r"(\ r _ r)"
VAL=r"[O (\ _ #headList) @@]"
def plain(op): return (f"[W {op} cre]", f"[W {op} @ {OUTS}]")
# rep-m: the miss as an argument: identity for plain items, "drop one" for inputs
Wm=r"(\ m o key raw (case [#unListData raw] [(\ p [p p]) (\ s h t [o (\ a (case [#equalsData a key] [m (case t [s s])] #headList)) h])]))"
F['rep-m']=prog(low,body(*plain(f"{I} {I}"),VAL.replace('@@',f"[W {CONST} O own ins]")),w=Wm)
# rep-i: the same, the identity bound once and used four times
F['rep-i']=F['rep-m'].replace(I,'I').replace("[O [O (\\ ins",f"(let (I {I}) [O [O (\\ ins",1)[:-1]+"))"
# rep-d: plain items push #headList, the miss always drops one, the hit gives back what it's handed (inputs: the field list)
Wd=r"(\ o key raw (case [#unListData raw] [(\ p [p p]) (\ s h t [o (\ a (case [#equalsData a key] (\ _ (case t [s s])) (\ d d))) h])]))"
F['rep-d']=prog(low,body(*plain("P"),VAL.replace('@@',"[#headList [W O own ins]]")),w=Wd).replace("[O [O (\\ ins",r"(let (P (\ k x [k x #headList])) [O [O (\ ins",1)[:-1]+"))"
# rep-z: plain items push the list that waited; miss and hit are the same for both
Wz=r"(\ o key raw (case [#unListData raw] [(\ p [p p]) (\ s h t [o (\ a (case [#equalsData a key] (\ _ (case t [s s])) #headList)) h])]))"
sig=r"(\ sg u2 [W (\ k x [k x u2]) cre sg])"
z=body(sig,"@Z",VAL.replace('@@',"[W O own ins]"))
e=f"[#constrData kt [#mkCons w [#mkCons {VAL.replace('@@','[W O own ins]')} {C}]]]"
z=body(sig,rf"(\ cs [W (\ k x [k x cs]) @ {OUTS}])",VAL.replace('@@',"[W O own ins]"))
F['rep-z']=prog(low,z,w=Wz)
# rep-d2: rep-d in the counter's own form, the rest of the list on the stack too
Wd2=r"(\ o key raw [(\ p [p p]) (\ s l (case l [o (\ a (case [#equalsData a key] (\ _ [s s]) (\ d _ d)))])) [#unListData raw]])"
F['rep-d2']=F['rep-d'].replace(Wd,Wd2)
# s8 with the finder
F['s8-rep-d2']=''
v=VAL.replace('@@',"[W O own ins]")
def s8(w,s,o): 
    return prog(r"(\ rg u @)",rf"(case (case [#unConstrData red] (\ tag (case [#unMapData (case u {s})] (\ _ [O (\ w [O (\ c _ (case (case [#unConstrData c] (\ kt cs (case tag [#equalsData cre [{o.replace('@',f'[#constrData kt [#mkCons w [#mkCons {v} {C}]]]')} cs]] [#lessThanEqualsInteger [#unIData [#headList cs]] {DL}]))) #chooseList)) w]) (case tag red rg)])))) error unit)",w=w)
F['UNSAFE-s8-w1']=s8(W1,*plain(I))
F['s8-rep-d2']=s8(Wd2,*plain("P")).replace("[W O own ins]","[#headList [W O own ins]]").replace("[O [O (\\ ins",r"(let (P (\ k x [k x #headList])) [O [O (\ ins",1)[:-1]+"))"
# s8 already names cs, so pushing the waiting list costs less there
F['s8-rep-z']=s8(Wz,sig,rf"W (\ k x [k x cs]) @ {OUTS}").replace(f"{OUTS} cs]]",f"{OUTS}]]")
if __name__=='__main__':
    for n,s in F.items():
        s+=')'*(s.count('(')-s.count(')')) if s.count('(')>s.count(')') else ''
        (D/f'{n}.src').write_text(s+'\n')
