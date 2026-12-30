"""r2-web: try named variants. A variant = skeleton pieces overridden. python3 t.py"""
import sys; sys.path.insert(0,'../../lab')
import uplc, cost, ctx
B=dict(
f0=r"(\ x (case [#unConstrData x] (\ _ #headList)))",
f1=r"(\ x [#headList (case [#unConstrData x] (\ _ #tailList))])",
find=r"(\ k v c raw _ [(\ w (case [#unListData raw] [w w])) (\ s h t (case [#equalsData [k h] v] [(\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)) (case t [s s])] (case c [f1 h] v)))])",
ada="[#lookupCoin $ $]",
lets="f0 {f0} f1 {f1} find {find} ada {ada}",
le="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]",
own="[f1 (case ins [find f0 [f0 purpose] false])]",
P=r"(\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))",
sel="purpose", X="[f0 [f0 (case (case tag (case ins (\ _ #tailList)) {le}) (case fields [find {P}] {sel}))]]",
sig=r"(case signers [find (\ x x) [f0 datum] true])",
final="(case [#equalsData {X} {sig}] unit)",
inner="datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData {own}]]]",
top=r"""(\ ctx (let ({lets})
 (case (case [#unConstrData ctx] #dropList) (\ tx rem (case rem (\ red more (case more (\ purpose nil
 (case [#unConstrData red] (\ tag fields (case [#unConstrData tx] (\ _ ins (case [#dropList 7 ins] (\ range signers
 (let ({inner}) {final})))))))))))))))""")
def src(**o):
    d={**B,**o}; s=d['top']
    for _ in range(8):
        for k,v in d.items(): s=s.replace('{'+k+'}',v)
    return s
def show(name,**o):
    s=src(**o)
    try:
        r=cost.score(uplc.parse(s)); print(f"{name:28} {r['award']} {r['bytes']}b {r['bits']} bits {r['steps']:.1f} steps")
        try: [uplc.evaluate(uplc.parse(s),c) for c in ctx.REFUNDS]
        except uplc.Fail: print('   REFUND FAILS')
    except uplc.Fail: print(name,'FAILS')
    return s
if __name__=="__main__":
    show('base')
    A=dict(find=r"(\ k v c raw _ [(\ w (case [#unListData raw] [w w])) (\ s h t (case [#equalsData [k h] v] [(\ z (case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 [f1 z]]]] z) z)) (case t [s s])] h))])",
      own="[f1 [f1 (case ins [find f0 [f0 purpose] false])]]", sel="range")
    A['X']=B['X'].replace("[f0 [f0 (case (case tag","[f0 [f0 [f0 (case (case tag")+"]"
    show('A found=h',**A)
    C=dict(A); C['lets']=r"f0 {f0} f1 {f1} cred (\ x [f0 [f0 [f1 x]]]) find {find} ada {ada}"; C['find']=A['find'].replace("[f0 [f0 [f1 h]]]","[cred h]").replace("[f0 [f0 [f1 z]]]","[cred z]")
    show('A+cred',**C)
    g=dict(A); g['lets']=r"f0 {f0} f1 {f1} c3 (\ x [f0 [f0 [f0 x]]]) find {find} ada {ada}"; g['X']=A['X'].replace('[f0 [f0 [f0 (','[c3 (')[:-2]; g['le']=B['le'].replace('[f0 [f0 [f0 range]]]','[c3 range]')
    show('A+c3',**g)
    show('f00',lets=r"f0 {f0} f1 {f1} g (\ x [f0 [f0 x]]) find {find} ada {ada}",find=B['find'].replace('[f0 [f0 [f1 h]]]','[g [f1 h]]').replace('[f0 [f0 z]]','[g z]'),X=B['X'].replace('[f0 [f0 (case','[g (case')[:-1],le=B['le'].replace('[f0 [f0 [f0 range]]]','[g [f0 range]]'))
