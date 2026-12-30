from gen import *
pf=r"(\ cmp p raw _ [(\ w (case [#unListData raw] [w w])) (\ s h t (case [p h] [(\ z (case [#equalsData [cmp h] [cmp z]] z)) (case t [s s])] h))])"
Pd=dict(find=pf,OWN=r"(case ins [find CRED (\ i [#equalsData [f0 purpose] [f0 i]])])",SIGN=r"(case signers [find (\ x x) [#equalsData CREATOR]])",
 FOUT=r"(case (case ins (\ _ #tailList)) [find (\ x x) ELIG])",ELIG=r"(\ o (case [funded OUTV] false [#equalsData addr [f0 o]]))")
best('pred',Pd)
best('pred-addr-first',dict(Pd,ELIG=r"(\ o (case [#equalsData addr [f0 o]] false [funded OUTV]))"))
# eq partially applied to f0-key: share \v i. eq v (f0 i)
best('pred-lov',dict(Pd,ada=r"(\ o [#lookupCoin $ $ [#unValueData [f1 o]]])",OWNV='[ada [f1 OWN]]',OUTV='[ada o]'))
# funded as an argument / own via case
best('U2',dict(u=r"(\ g x (case [#unConstrData x] g))",f0=r"[u (\ _ #headList)]",
  BODY=r"""(case [u #dropList ctx] [u (\ _ ins rem (case rem [u (\ tag fields more (case more (\ purpose _ (case [#dropList 7 ins] (\ range signers LETS)))))]))])"""))
best('U2-ctx',dict(u=r"(\ g x (case [#unConstrData x] g))",f0=r"[u (\ _ #headList)]",
  BODY=r"""[u (\ _ parts (case parts [u (\ _ ins rem (case rem [u (\ tag fields more (case more (\ purpose _ (case [#dropList 7 ins] (\ range signers LETS)))))]))])) ctx]"""))
# inline rem order: nested currying without helper
best('curry',dict(BODY=r"""(case (case [#unConstrData ctx] #dropList) (\ tx (case [#unConstrData tx] (\ _ ins rem (case rem (\ red (case [#unConstrData red] (\ tag fields more (case more (\ purpose _ (case [#dropList 7 ins] (\ range signers LETS))))))))))))"""))
# v last so that addr can be passed by case directly
fv=BASE['find'].replace(r"\ cmp k v raw _",r"\ cmp k raw _ v")
best('v-last',dict(find=fv,OWN="[(case ins [find CRED f0]) [f0 purpose]]",SIGN=r"[(case signers [find (\ x x) (\ x x)]) CREATOR]",FOUT=r"[(case (case ins (\ _ #tailList)) [find (\ x x) ELIG]) addr]"))
# return v on hit is only for non-inputs; returning a chosen thing r
best('datum-inline',dict(LETS="(let (funded [#lessThanEqualsInteger OWNV]) INNER)",MARK='tx',CREATOR='[f0 [f0 [f1 purpose]]]',DEADLINE='[f1 [f0 [f1 purpose]]]'))
best('letc2',dict(LETS="(letc (datum DATUM funded [#lessThanEqualsInteger OWNV]) INNER)"))
best('hd-let',dict(hd='#headList',f0=r"(\ x (case [#unConstrData x] (\ _ hd)))",f1=r"(\ x [hd (case [#unConstrData x] (\ _ #tailList))])"))
best('k0-let',dict(k0=r"(\ _ #headList)",f0=r"(\ x (case [#unConstrData x] k0))"))
best('T-let',dict(tl2=r"(\ _ #tailList)",f1=r"(\ x [#headList (case [#unConstrData x] tl2)])",FOUT=r"(case (case ins tl2) [find (\ x x) ELIG addr])"))
