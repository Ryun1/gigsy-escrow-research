# second round: shared descent and the three proofs (redeemer's tag T, credential's tag K, leftover fields F)
from pathlib import Path
D=Path(__file__).parent; hd="(\\ _ #headList)"
def prog(body,dat="cre dl _ _",time="[O [O (\\ ext closed _ u",end=")]]",snd=False):
    s=f"""(let ({"snd "+hd+" " if snd else ""}W (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])) O (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))))
[O [O (\\ ins tx cr (case cr (\\ red more (case more [O (\\ own opt _ (case opt [O [O (\\ {dat} (case [#dropList 6 tx] {time}
 (case {body} error unit){end}))]]))]))))]])"""
    if snd: a,b=s.split(hd,1); s=a+hd+b.replace(hd,"snd")
    return s
def se(K,nd,rest="closed"): return f"[W [#equalsData [#constrData {K} [#mkCons w [#mkCons [O {hd} [W [O (\\ r res (case [#equalsData own r] false (constr 1 res)))] ins]] [#mkCons {nd} {rest}]]]]] (case tx {hd})]"
M="[#unMapData (case u [W [#equalsData cre]])]"
def first(x): return f"(case [#unConstrData {x}] {hd})"
def LE(s,ok): return f"(case [#lessThanEqualsInteger [#unIData {s}] [#unIData [#headList dl]]] {ok})"
def key(c,x): return f"(case [#unConstrData {c}] (\\ kt {x}))"
o={}
m1=(D/"m1.src").read_text()
o["m2"]=m1.replace("[#unListData (data 82d87980d87a80)]","[O (\\ _ [#mkCons [#constrData tag e]]) low]").replace("cre dl _ _","cre dl e _")
nd="[#constrData tag extra]"
o["m3"]=prog(f"(case {M} (\\ _ tail (case [#unConstrData red] (\\ tag fs [(\\ w [O (\\ c _ (case tag (case [#equalsData cre {key('c',se('kt','[#constrData tag [#tailList fs]]'))}] tail) {LE('c','fs')})) w]) (case fs (\\ a _ a) ext)]))))")
m4=f"(case {M} (\\ _ tail (case [#unConstrData red] (\\ tag fs (case tag (case fs (\\ w extra (case [#equalsData cre {key(first('w'),se('kt',nd))}] tail))) {LE(first('ext'),'fs')})))))"
o["m4"]=prog(m4)
m5=f"[(case [#unConstrData red] (\\ tag fs (case tag (case fs (\\ w extra (case [#equalsData cre {key(first('w'),se('kt',nd))}] #tailList))) {LE(first('ext'),'(\\ _ fs)')}))) {M}]"
o["m5"]=prog(m5); o["m5s"]=prog(m5,snd=True)
# the tag decides, fields and tail wait; chooseList ends both, the refund with the deadline's list as its non-empty condition
m6=f"(case [#unConstrData red] (\\ tag (case {M} (\\ _ (case tag [O (\\ w (case [#equalsData cre {key(first('w'),se('kt','[#constrData tag e]'))}] #chooseList)) red] {LE(first('ext'),'[#chooseList dl]')})))))"
o["m6"]=prog(m6,dat="cre dl e _")
for n,s in o.items(): (D/f"{n}.src").write_text(s.rstrip()+"\n")
