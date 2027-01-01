"""build.py   the programs of e-tag; every file is for check.sh, the names in memo.md"""
import os,sys; H=os.path.dirname(os.path.abspath(__file__))+'/'
W=r"(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))"
O=r"(\ k x (case [#unConstrData x] (\ _ fs (case fs k))))"; N=r"(\ _ #headList)"
SIG="(case g [W [#equalsData cre]])"; DL="[#unIData [#headList dl]]"; ST=f"[#unIData (case [#unConstrData bnd] {N})]"
TIME=f"[#lessThanInteger {DL} {ST}]"; LTE=f"[#lessThanEqualsInteger {ST} {DL}]"; M=f"[#unMapData {SIG}]"
CRED=f"(case [#unConstrData w] {N})"
V=lambda miss="false": f"[O {N} [W [O (\\ r res (case [#equalsData r own] {miss} (constr 1 res)))] ins]]"
PAY=lambda a,b,miss="false",ex="ex": f"[W [#equalsData [#constrData {a} [#mkCons w [#mkCons {V(miss)} [#mkCons [#constrData {b} {ex}] closed]]]]] (case tx {N})]"
KEY=lambda a="kt",b="kt",miss="false": f"(case [#unConstrData {CRED}] (\\ kt {PAY(a,b,miss)}))"
KDROP=f"[{PAY('tag','tag')} (case [#unConstrData {CRED}] #dropList)]"
A=lambda key,end="#tailList": f"(case [#equalsData cre {key}] {end})"
END="error unit"
def prog(z,end=END,o=O,head=r"(\ red (case [#unConstrData red] (\ tag fs more (case more",tail="))))"):
    return f"""(let (W {W} O {o})
[O [O (\\ ins tx cr (case cr {head} [O (\\ own opt _ (case opt [O [O (\\ cre dl nil _ (case [#dropList 6 tx] [O [O (\\ bnd closed _ g
 (case {z} {end}))]]))]]))]{tail}))]])
"""
def named(s): return "(let (N "+N+" "+s.replace(N,"N")[len("(let ("):]
fork=lambda a,r,sc="fs": f"(case {sc} (\\ w ex {a}) {r})"
D={}
D["ctl"]=prog(f"[{fork(A(KEY()),f'[#lessThanInteger {DL}]')} [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
D["swap"]=prog(f"[(case tag #tailList [#lessThanInteger {DL}]) [{fork(A(KEY(),'#unMapData'),f'(\\ _ {ST})')} {SIG}]]")
# the hole's own floor: 1448-T with the start read as a number
D["UNSAFE-floor"]=prog(f"[{fork(A(KEY('kt','tag')),f'(\\ _ {TIME})')} {M}]")
# tag eaten where it falls: the fields without their first TAG
drop=lambda z: prog(z,head=r"(\ red more (case more",tail="))")
D["UNSAFE-drop"]=drop(f"[{fork(A(KEY()),f'(\\ _ {TIME})','(case [#unConstrData red] #dropList)')} {M}]")
# the winner's key by its tag, both slots of the payment for the redeemer's tag
D["UNSAFE-kdrop"]=prog(f"[{fork(A(KDROP),f'(\\ _ {TIME})')} {M}]")
# a refund returns its tag
RT=f"(\\ _ (case {LTE} tag))"
D["UNSAFE-ret"]=prog(f"[{fork(A(KEY('kt','tag')),RT)} {M}]")
D["UNSAFE-ret-outer"]=prog(f"[{fork(A(KEY('tag','kt')),RT)} {M}]")
D["UNSAFE-ret-miss"]=prog(f"[{fork(A(KEY('kt','kt','tag')),RT)} {M}]")
D["UNSAFE-ret-both"]=prog(f"[{fork(A(KEY('kt','tag','tag')),RT)} {M}]")
D["ret-kdrop"]=prog(f"[{fork(A(KDROP),RT)} {M}]")
# no fields gives the tag as a number, and that number picks the refund; the award hands on a list, so 0 stays short of arguments
D["UNSAFE-pick"]=prog(f"[(case {fork(A(KEY('tag','kt'),'closed'),'tag')} (\\ _ _ #tailList) (\\ _ {TIME})) {M}]")
OT=r"(\ k x (case [#unConstrData x] (\ tg fs (case fs k tg))))"
D["UNSAFE-otag"]=prog(f"[(case [O (\\ w ex {A(KEY(),'closed')}) red] (\\ _ _ #tailList) (\\ _ {TIME})) {M}]",o=OT,head=r"(\ red more (case more",tail="))")
# path by tag, "no field" eaten where it falls
D["null"]=prog(f"[(case tag {fork(A(KEY()),'error').replace(' error)',')')} (\\ _ (case {LTE} [#nullList fs]))) {M}]")
D["fs-last"]=prog(f"[(case tag {fork(A(KEY()),'error').replace(' error)',')')} (\\ _ (case {LTE} fs))) {M}]")
# whole redeemer: a refund's is Data True, which the lower bound always holds
D["UNSAFE-true"]=prog(f"[(case [#equalsData red [#headList closed]] [O (\\ w ex {A(KEY())}) red] (\\ _ {TIME})) {M}]",head=r"(\ red more (case more",tail="))")
# a refund under tag 1 gets the searched-out #headList as a function
D["fun"]=prog(f"[{fork(A(KEY()),f'(\\ h [#lessThanInteger [#unIData [h dl]] [#unIData (case [#unConstrData bnd] (\\ _ h))]])')} [(case tag #unMapData {N}) {SIG}]]")
# from e-sign's frame (x-c05188/e-sign/pick.src): false is the good answer on both paths, one branch at the end
PICKM=lambda m: f"[O (case {m} (\\ _ #chooseList)) w]"
KC=lambda c,a="kt",b="kt": f"(case [#unConstrData {c}] (\\ kt {PAY(a,b)}))"
RM="[#unMapData m]"; one=lambda z: prog(z,end="unit"); EQ=lambda key: f"[#equalsData cre {key}]"
D["UNSAFE-p-ctl"]=one(f"[{fork('m '+EQ(KC(PICKM(RM))),f'(\\ _ {LTE})')} {SIG}]".replace("(\\ w ex m ","(\\ w ex m "))
D["p-ctl"]=one(f"[{fork('m '+EQ(KC(PICKM('m'))),f'[#lessThanEqualsInteger {ST}]')} [(case tag #unMapData (\\ _ {DL})) {SIG}]]")
# tag on the payment, key's tag on the datum
D["UNSAFE-p-outer"]=one(f"[{fork('m '+EQ(KC(PICKM(RM),'tag','kt')),f'(\\ _ {LTE})')} {SIG}]")
# each path proves its own half: hash by the key's tag, refund by a choice
D["p-halves"]=one(f"[{fork('m '+EQ('['+PAY('tag','tag')+' (case [#unConstrData '+PICKM(RM)+'] #dropList)]'),f'(\\ _ (case tag error {LTE}))')} {SIG}]")
# the map's tail falls into whatever the tag chose: the award gets [#chooseList TAIL], the refund the deadline
D["p-pk"]=one(f"[{fork('pk '+EQ(KC('[O pk w]')),f'[#lessThanEqualsInteger {ST}]')} (case {M} (\\ _ (case tag #chooseList (\\ _ {DL}))))]")
# the same, but the pick is between the poster's key and the deadline, which #equalsData refuses
D["UNSAFE-p-tail"]=one(f"[{fork('[#equalsData '+KEY()+']',f'[#lessThanEqualsInteger {ST}]')} [(case {M} (\\ _ (case tag #chooseList (\\ _ _ z z)))) cre {DL}]]")
# the tag chooses the bare builtin and both paths feed it the same arguments
D["UNSAFE-p-bare"]=one(f"[(case {M} (\\ _ (case tag #chooseList (\\ _ #lessThanEqualsInteger)))) {fork(EQ(KEY()),ST)} {DL}]")
# no choice at all: the tag is an index into [redeemers, deadline]
D["p-index"]=one(f"[{fork('m '+EQ(KC(PICKM(RM))),f'(\\ d [#lessThanEqualsInteger {ST} [#unIData d]])')} [#headList [#dropList tag [#mkCons {SIG} dl]]]]")
# the tag chooses where the start is read
D["bnd"]=prog(f"[{fork(A(KEY()),f'[#lessThanInteger {DL}]')} [(case [#unConstrData bnd] (case tag (\\ _ _ #unMapData) (\\ _ sl _ [#unIData [#headList sl]]))) {SIG}]]")
# the map is named for both paths, so the fields choose one side of the comparison and the tag the other
LS=f"[#lessThanEqualsInteger {ST}]"; bind=lambda z,n="m": one(f"[(\\ {n} {z}) {SIG}]")
KP=KC(PICKM(RM))
D["two-a"]=bind(f"[(case tag [#equalsData cre] {LS}) (case fs (\\ w ex {KP}) {DL})]")
D["two-b"]=bind(f"[(case fs (\\ w ex [#equalsData {KP}]) {LS}) (case tag cre {DL})]")
KT=KC("[O [#chooseList t] w]")
D["two-t"]=prog(f"(case {M} (\\ _ t [(case tag [#equalsData cre] {LS}) (case fs (\\ w ex {KT}) {DL})]))",end="unit")
# the tag chooses both whole sides: a refund's fields aren't proved empty
D["UNSAFE-whole"]=bind(f"(case tag [#equalsData cre (case fs (\\ w ex {KP}))] {LTE})")
# "less than 1" on the difference of the times is start > deadline: a 1 on the refund for the tag to stand in, but one-sided
D["UNSAFE-minus"]=bind(f"[(case fs (\\ w ex [#equalsData {KC(PICKM(RM),'kt','tag')}]) [#lessThanInteger [#subtractInteger {ST} {DL}]]) (case fs (\\ _ _ cre) tag)]")
for n in list(D):
    if D[n].count(N)>3: D[n+"-n"]=named(D[n])
WHY={'floor': "a refund with any tag; an award with tag 1 and an output's datum hash, or tag 2 and an output's datum", 'drop': 'the tag counts fields dropped: Constr t with t+1 fields is an award, with t or fewer a refund', 'kdrop': 'a refund with any tag', 'ret': "an award with tag 1 and an output's datum hash, or tag 2 and an output's datum", 'ret-outer': "Constr 0 [script, hash] when the script's output has that datum hash", 'ret-miss': 'an award with any tag when our input comes first', 'ret-both': 'as UNSAFE-ret, when our input comes first', 'pick': "Constr 0 [script, hash] when the script's output has that datum hash", 'otag': 'an award with any tag', 'true': 'an award with any tag', 'p-ctl': 'any tag, on both paths', 'p-outer': "a refund with any tag; Constr 0 [script, hash] when the script's output has that datum hash", 'p-tail': "Constr 0 [] as a refund with two redeemers; also refuses an award whose deadline isn't a number", 'p-bare': "two redeemers on an award when the deadline is 0; also refuses an award whose deadline isn't a number", 'whole': "a refund's fields are never proved empty", 'minus': 'less than TAG is one-sided'}
for n,s in D.items():
    assert s.count("(")==s.count(")") and s.count("[")==s.count("]"),n
    if n.startswith("UNSAFE-"):
        k=n[7:]; k=k if k in WHY else k[:-2]; s="# UNSAFE: "+WHY[k]+"\n"+s
    open(H+n+".src","w").write(s)
