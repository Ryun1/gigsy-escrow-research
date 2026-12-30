from pathlib import Path
D0=Path(__file__).parent
H=r'''(\ ctx (let (f0 (\ x (case [#unConstrData x] (\ _ #headList))) f1 (\ x [#headList (case [#unConstrData x] (\ _ #tailList))]) find (\ k raw _ v c [(\ w (case [#unListData raw] [w w])) (\ s h t (case [#equalsData [k h] v] [(\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] ZC] z) z)) (case t [s s])] RET))]) ada [#lookupCoin $ $])
 (case (case [#unConstrData ctx] #dropList) (\ tx rem (case rem (\ red more (case more (\ purpose nil
 (case [#unConstrData red] (\ tag fields (case [#unConstrData tx] (\ _ ins (case [#dropList 7 ins] (\ range signers
 (let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData OWNV]]])
  TAIL)))))))))))))))'''
own="[(case ins [find f0]) [f0 purpose] false]"
K="(\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))"
SIG="[(case signers [find (\\ x x)]) [f0 datum] true]"
OUT="(case ins (\\ _ #tailList))"
D="[#unIData [f1 datum]]"
R=lambda x:"(\\ x _ [#lessThanEqualsInteger [#unIData "+x+"] "+D+"])"
old=dict(ZC="[f0 [f0 z]]",RET="(case c [f1 h] v)",OWNV="[f1 "+own+"]")
new=dict(ZC="[f0 [f0 [f1 z]]]",RET="h",OWNV="[f1 [f1 "+own+"]]")
def mk(n,d,tail,head=H):
    s=head
    for a,b in dict(d,TAIL=tail).items(): s=s.replace(a,b)
    (D0/n).write_text(s+"\n")
fin=lambda op,x,s=SIG:"(case ["+op+" "+x+" "+s+"] unit)"
opT=lambda r:"(case tag #equalsData "+r+")"
sel=lambda fb:"(case fields (case "+OUT+" [find "+K+"]) "+fb+")"
c2=lambda x:"[f0 [f0 "+x+"]]"
c3=lambda x:"[f0 "+c2(x)+"]"
ERR="(case tag error range)"
if __name__=="__main__":
    mk("UNSAFE-a2-hole.src",old,fin(opT(R("[f0 x]")),c2(sel("range"))))
    mk("a3-error.src",old,fin(opT(R("[f0 x]")),c2(sel(ERR))))
    mk("UNSAFE-b2-h-hole.src",new,fin(opT(R("x")),c3(sel("range"))))
    mk("UNSAFE-b3-h-error-datum-marker.src",new,fin(opT(R("x")),c3(sel(ERR))))
