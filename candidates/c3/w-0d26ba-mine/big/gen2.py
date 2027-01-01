from pathlib import Path
B=Path(__file__).resolve().parents[2]
def sub(s,*ab):
    for a,b in zip(ab[::2],ab[1::2]):
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
def w(n,s): Path(n+'.src').write_text(s.strip()+"\n")
rcb=(B/'escrow/w-0d26ba/rc-b.src').read_text(); a1=(B.parent/'r2-steps/a1.src').read_text(); ew=(B/'escrow/w-0d26ba/early-w.src').read_text()
o1=Path('g1aa.src').read_text(); m1=(B/'escrow/best-10289.src').read_text()
# tom's (case kt tag) as the payment's constructor, in the constant-tail layout, in place of (case tag (\ w ..))
w('t-tom-rcb', sub(rcb,"(case fields (case tag (\\ w (case [#equalsData poster","(case fields (\\ w (case [#equalsData poster","[#constrData kt ","[#constrData (case kt tag) ","#chooseList))) (\\ _ [open","#chooseList)) (\\ _ [open"))
# Ennyw's: the map opened first, its tail and the redeemer's tag returned by name
w('t-ennyw-a1', sub(o1,"(case [(case [#unConstrData red]","(case (case [#unMapData (case u [W [#equalsData cre]])] (\\ _ tail (case [#unConstrData red]"," #tailList)) (case [#lessThan"," tail)) (case [#lessThan","(\\ _ tag))))) [#unMapData (case u [W [#equalsData cre]])]]","tag)))))"))
# iamwilco's F check (case extra error ..) and #tailList, on the constant tail with T by dispatch, range pushed only for the refund
w('t-iam-early', sub(ew,"(\\ w (case [#equalsData poster","(\\ w extra (case extra error (case [#equalsData poster"," #chooseList))"," (\\ t _ t))))"))
W01=(B/'counter/best-7937.src').read_text()
# counter: info handed on by (case [#tailList q] ..) as in Ennyw's, tom's and iamwilco's
w('c-tail-info', sub(W01,"[W (case q (\\ _ #headList)) [J","[(case [#tailList q] W) [J","(\\ key V k","(\\ key V _ k","[W o]","[W o nil]"))
# counter: dropping by the tag (ramosn's opener) for all but info and the new datum
w('c-drop', sub(W01,"[J (\\ key V k","(\\ key V k","(case V k))))] k))])])","(case V k))))] k))]))"  ) if False else W01)
F="(\\ key V k [(\\ z [z z]) (\\ z l (case l [J (\\ a r (case [#equalsData a key] [z z] (case r (case V k))))] k))])"
w('c-drop', "[(\\ J [(\\ F [J [J (\\ ins T q (case [#tailList [#unMapData [#headList [#dropList 8 T]]]] error [(case [#unConstrData (case q (\\ _ #headList))] (\\ _ f (case f F))) [J (\\ n _ _ o _ _ [(\\ G [G (\\ val _ v D (case [#equalsData v val] error (case [#subtractInteger [#unIData (case [#unConstrData [#headList D]] (\\ _ #headList))] [#unIData n]] error [G unit]))) [#unListData (case T (\\ _ #headList))]]) [J F o]])] [#unListData ins]]))]]) "+F+"]) (\\ k x (case (case [#unConstrData x] #dropList) k))]")
