import warnings; warnings.filterwarnings('ignore')
from t import *
b=src(); R=lambda s,*rs:[s:=s.replace(x,y) for x,y in rs][-1]
def m(n,s):
    try:
        t=uplc.parse(s); r=cost.score(t); print(f"{n:58} {r['award']} ({r['award']-12856:+d}) {r['bits']} bits ({r['bits']-1719:+d}) {r['steps']-352.33:+.1f} steps")
        [uplc.evaluate(t,c) for c in ctx.REFUNDS]
    except uplc.Fail: print(n,'FAILS')
L="f0 {f0} f1 {f1} find {find} ada {ada}"
# (a) Scalus LetChainRegroup / Plutus ApplyToCase
top2=B['top'].replace("(let ({lets})","(letc (f0 {f0} f1 {f1} ada {ada}) (let (find {find})").replace("{final})))))))))))))))","{final}))))))))))))))))")
m('case-constr group f0,f1,ada', src(top=top2))
# (b) Plutus PolyBuiltin / Pebble hoistForcedNatives
m('hoist forced headList', src(lets="hd #headList "+L,f0=B['f0'].replace('#headList','hd'),f1=B['f1'].replace('#headList','hd')))
m('hoist forced tailList', src(lets="tl #tailList "+L,f1=B['f1'].replace('#tailList','tl'),X=B['X'].replace('#tailList','tl')))
m('hoist (\\ _ #tailList)', src(lets="tl (\\ _ #tailList) "+L,f1=B['f1'].replace('(\\ _ #tailList)','tl'),X=B['X'].replace('(\\ _ #tailList)','tl')))
m('hoist (\\ _ #headList) once per script', src(lets="hh (\\ _ #headList) "+L,f0=B['f0'].replace('(\\ _ #headList)','hh')))
# (c) Scalus CCE, one hole: open = \g x. case (unConstrData x) g
m('CCE open=\\g x, f0,f1', src(lets="u (\\ g x (case [#unConstrData x] g)) "+L,f0="[u (\\ _ #headList)]",f1="(\\ x [#headList [u (\\ _ #tailList) x]])"))
s=src(lets="u (\\ x g (case [#unConstrData x] g)) "+L,f0="(\\ x [u x (\\ _ #headList)])",f1="(\\ x [#headList [u x (\\ _ #tailList)]])",)
m('CCE hoist unConstrData', src(lets="q #unConstrData "+L,top=B['top'].replace('#unConstrData','q'),f0=B['f0'].replace('#unConstrData','q'),f1=B['f1'].replace('#unConstrData','q')))
m('CCE lovelace of field 1', src(lets="f0 {f0} f1 {f1} find {find} ada (\\ x [#lookupCoin $ $ [#unValueData [f1 x]]])",P=B['P'].replace('[ada [#unValueData [f1 o]]]','[ada o]'),inner=B['inner'].replace('[ada [#unValueData {own}]]','[ada (case ins [find f0 [f0 purpose] false])]')))
m('CCE f1 as nth via dropList partial', src(f1="(\\ x [#headList (case [#unConstrData x] (\\ _ [#dropList 1]))])"))
# (d) fixpoints
F=B['find']; body=F[F.index('(\\ s h t'):-2]
b1=body.replace('(\\ s h t ','(\\ s l (case l (\\ h t ').replace('(case t [s s])','[s s t]')+'))'
m('fix: (\\w. w w)(\\s l. case l ..), list applied after', src(find="(\\ k v c raw _ [(\\ w [w w]) "+b1+" [#unListData raw]])"))
m('fix: \\w. w w L with L inside', src(find="(\\ k v c raw _ [(\\ w [w w [#unListData raw]]) "+b1+"])"))
b2=body.replace('(\\ s h t ','(\\ h t s ').replace('(case t [s s])','(case t (\\ a b [s a b s]))')
m('fix: s last (Tromp x-last form)', src(find="(\\ k v c raw _ [(\\ w (case [#unListData raw] (\\ a b [w a b w]))) "+b2+"])"))
# (e) shared unfold: go = \s l. case l [s s]
m('shared unfold g=\\s l.(case l [s s])', src(lets="g (\\ s l (case l [s s])) "+L,find=F.replace('(\\ w (case [#unListData raw] [w w]))','(\\ w [g w [#unListData raw]])').replace('(case t [s s])','[g s t]')))
m('OpShin inline: datum', src(inner=B['inner'].replace('datum [f0 [f1 purpose]] ',''),P=B['P'].replace('datum','purpose'),le=B['le'].replace('datum','[f0 [f1 purpose]]'),sig=B['sig'].replace('datum','[f0 [f1 purpose]]')))
m('OpShin inline: ada', src(lets="f0 {f0} f1 {f1} find {find}",P=B['P'].replace('ada','#lookupCoin $ $').replace('[funded [#lookupCoin','[funded [#lookupCoin'),inner=B['inner'].replace('ada','#lookupCoin $ $')))
