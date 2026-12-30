"""Skeletons that do not descend from the record's find/flag loop. python3 skel.py : price, then quick fuzz."""
import sys,subprocess; sys.path.insert(0,'lab')
import uplc,cost,fuzz,random,ctx
from pathlib import Path
D=Path('candidates/r2-scratch')
F0="f0 (\\ x (case [#unConstrData x] (\\ _ #headList)))"
F1="f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
ADA="ada [#lookupCoin $ $]"
OPEN="(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers "
def prog(lets,body):
    s="(\\ ctx (let ("+" ".join(lets)+") "+OPEN+body
    return s+")"*(s.count("(")-s.count(")"))
TIME="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
DAT="datum [f0 [f1 purpose]]"
LOV=lambda x:f"[ada [#unValueData [f1 {x}]]]"
S={}
# S1: lazy right fold; each list brings its own step function (h, delayed rest)
S['s1-foldr']=prog([F0,F1,ADA,"fold (\\ f raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t [f h (~ (case t [s s]))])])"],
 "(let ("+DAT+" funded [#lessThanEqualsInteger "+LOV("(case ins [fold (\\ h r (case [#equalsData [f0 h] [f0 purpose]] [(\\ z (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z)) !r] [f1 h]))])")+"]) "
 "(case [#equalsData [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields (\\ w n (case n error [fold (\\ o r (case [funded "+LOV("o")+"] !r (case [#equalsData [f0 o] w] !r w)))])) purpose))]]"
 " (case signers [fold (\\ x r (case [#equalsData x [f0 datum]] !r x))])] unit)")
# S2: shared fixpoint, separate loops; generic key search for signers and outputs only
S['s2-fix']=prog([F0,F1,ADA,"fix (\\ f raw _ [(\\ w (case [#unListData raw] [w w])) f])","find (\\ k v [fix (\\ s h t (case [#equalsData [k h] v] (case t [s s]) v))])"],
 "(let ("+DAT+" funded [#lessThanEqualsInteger "+LOV("(case ins [fix (\\ s h t (case [#equalsData [f0 h] [f0 purpose]] [(\\ z (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z)) (case t [s s])] [f1 h]))])")+"]) "
 "(case [#equalsData [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields (\\ w n (case n error [find (\\ o (case [funded "+LOV("o")+"] datum [f0 o])) w])) purpose))]]"
 " (case signers [find (\\ x x) [f0 datum]])] unit)")
# S3: flagless search returning the rest of the list; success IS the empty end of the last scan (no other lock after mine)
LS="seek (\\ k v [(\\ w [w w]) (\\ s l (case l (\\ h t (case [#equalsData [k h] v] [s s t] l)) unit))])"
S['s3-tail']=prog([F0,F1,ADA,LS,"cred (\\ h [f0 [f0 [f1 h]]])"],
 "(let ("+DAT+") (case [seek f0 [f0 purpose] [#unListData [#headList ins]]] (\\ own rest (let (funded [#lessThanEqualsInteger "+LOV("[f1 own]")+"]) "
 "(case [#equalsData [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields (\\ w n raw _ (case n error [f0 [#headList [seek (\\ o (case [funded "+LOV("o")+"] datum [f0 o])) w [#unListData raw]]]])) purpose))]]"
 " [#headList [seek (\\ x x) [f0 datum] [#unListData [#headList signers]]]]] [seek cred [cred own] rest])")
# S4: two scans of the inputs, first by ref then by credential; the two answers must be the same input
S['s4-two-scan']=prog([F0,F1,ADA,"find (\\ k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] (case t [s s]) h))])","cred (\\ h [f0 [f0 [f1 h]]])"],
 "(let ("+DAT+" own (case ins [find f0 [f0 purpose]]) funded [#lessThanEqualsInteger "+LOV("[f1 own]")+"]) "
 "(case [#equalsData [f0 [f0 [f0 (case (case tag (case ins (\\ _ #tailList)) "+TIME+") (case fields (\\ w n (case n error [find (\\ o (case [funded "+LOV("o")+"] datum [f0 o])) w])) range))]]]"
 " (case signers [find (\\ x x) [f0 datum]])] (case [#equalsData own (case ins [find cred [cred own]])] error unit))")
# S5: the redeemer is never opened: the award compares it with a rebuilt Constr 0 [address]; the refund with Constr 1 []
OP5=OPEN.replace("(case [#unConstrData red] (\\ tag fields ","")
S['s5-rebuild']=(lambda b:b+")"*(b.count("(")-b.count(")")))("(\\ ctx (let ("+" ".join([F0,F1,ADA,"find (\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)) (case t [s s])] (case c [f1 h] h)))])"])+") "+OP5+
 "(let ("+DAT+" funded [#lessThanEqualsInteger "+LOV("(case ins [find f0 [f0 purpose] false])")+"]) "
 "(case [#equalsData [f0 [f0 (case [#equalsData red [#constrData 1 nil]] [f0 (case ins (\\ _ l (case [#tailList l] [find (\\ o (case [funded "+LOV("o")+"] datum [#constrData 0 [#mkCons [f0 o] nil]])) red true])))] (case "+TIME+" purpose))]] (case signers [find (\\ x x) [f0 datum] true])] unit)")
# S6: continuation-style opener, no accessors: every structure is opened once into (first, rest)
OP="op (\\ x k (case [#unConstrData x] (\\ _ l (case l k))))"
S['s6-cps']=(lambda b:b+")"*(b.count("(")-b.count(")")))("(\\ ctx (let ("+OP+" hd (\\ x [op x (\\ a _ a)]) ada [#lookupCoin $ $]"
 " find (\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case c (case [#equalsData [hd [hd [op h (\\ _ r [#headList r])]]] [hd [hd z]]] z) z)) (case t [s s])] (case c [op h (\\ _ r [#headList r])] v)))])) "
 "[op ctx (\\ tx rem (case rem (\\ red more [op [#headList more] (\\ own r [op [hd [#headList r]] (\\ pk dl [op tx (\\ inputs ins "
 "(let (lov (\\ o [op o (\\ _ r [ada [#unValueData [#headList r]]])]) funded [#lessThanEqualsInteger [lov [find hd own false inputs unit]]]) "
 "(case [#dropList 6 ins] (\\ range signers (case [#unConstrData red] (\\ tag fields (case [#equalsData [hd [hd (case (case tag [#tailList ins] [#lessThanEqualsInteger [#unIData [hd [hd [hd range]]]] [#unIData [#headList dl]]]) (case fields [find (\\ o (case [funded [lov o]] own [hd o]))] [#headList more]))]]"
 " (case signers [find (\\ x x) pk true])] unit)))))))")
if __name__=="__main__":
    import re
    real=cost.load(uplc.ROOT/"data/intel/2026-12-27T1358-Ennyw-1193.hex")
    for k,s in S.items():
        # close by bracket stack
        st=[];o=[]
        for c in s:
            if c in "([": st.append(c)
            if c in ")]":
                while st and st[-1]!={')':'(',']':'['}[c]: o.append({'(':')','[':']'}[st.pop()])
                if not st: continue
                st.pop()
            o.append(c)
        while st: o.append({'(':')','[':']'}[st.pop()])
        s="".join(o); (D/f"{k}.src").write_text(s+"\n")
        try: t=uplc.parse(s); r=cost.score(t)
        except Exception as e: print(k,"FAILS",type(e).__name__,e); continue
        R=random.Random(7); d=0
        for i in range(1500):
            runs=fuzz.gen(R); d+= all(fuzz.ok(real,c) for c in runs)!=all(fuzz.ok(t,c) for c in runs)
        print(f"{k:14} {r['award']} {r['bytes']}B bits {r['bits']} steps {r['steps']:.0f} exec {r['award']-44*r['bytes']}  fuzz1500 diffs {d}")
