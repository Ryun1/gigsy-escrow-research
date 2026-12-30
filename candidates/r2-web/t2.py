import warnings; warnings.filterwarnings('ignore')
from t import *
idf=r"(\ x x)"
W=r"[(\ w (case [#unListData raw] [w w])) (\ s h t {step})]"
def mk(name,save=None,**o):
    s=show(name,**o)
    if save: open(save,'w').write(s)
A=dict(own="[f1 [f1 (case ins [find f0 [f0 purpose] false])]]",sel="range",X=B['X'].replace("[f0 [f0 (case (case tag","[f0 [f0 [f0 (case (case tag")+"]")
# G: flag replaced by g with [g h] vs [g z]; identity is false for signers and outputs because h==z would have matched
credl=r"(\ i [f0 [f0 [f1 i]]])"
stepG=r"(case [#equalsData [k h] v] [(\ z (case [#equalsData [g h] [g z]] z)) (case t [s s])] h)"
nilchk=r"(case fields (\ winner more (case more error [find {idg} {P} winner])) range)"
for tag,extra,idg in [("G",'',idf),("G+id",r"id (\ x x) ",'id')]:
    G={**A,'find':r"(\ g k v raw _ "+W.replace('{step}',stepG)+")",'own':"[f1 [f1 (case ins [find "+credl+" f0 [f0 purpose]])]]",
       'sig':"(case signers [find {idg} {idg} [f0 datum]])",'idg':idg,'lets':extra+B['lets'],
       'X':A['X'].replace("(case fields [find {P}] {sel})",nilchk)}
    mk(tag,save=tag+'.src',**G)
# U2m: two passes, no unwinding
step2=r"(case [#equalsData [k h] v] (case t [s s]) h)"
U={**A,'find':r"(\ k v raw _ "+W.replace('{step}',step2)+")",'sig':r"(case signers [find (\ x x) [f0 datum]])",'X':A['X'].replace("(case fields [find {P}] {sel})",nilchk.replace('{idg} ',''))}
U2={**U,'lets':"f0 {f0} f1 {f1} find {find} ada {ada} cred "+credl,
 'inner':r"datum [f0 [f1 purpose]] own (case ins [find f0 [f0 purpose]]) one (case ins [find cred [cred own]]) funded (case [#equalsData own one] error [#lessThanEqualsInteger [ada [#unValueData [f1 [f1 own]]]]])"}
mk('U2 modern','U2m.src',**U2)
U1={**U,'lets':"f0 {f0} f1 {f1} find {find} ada {ada} cred "+credl,'own':r"[f1 [f1 (case ins [find (\ i [f0 (case ins [find cred [cred i]])]) [f0 purpose]])]]"}
mk('U1 modern','U1m.src',**U1)
# award/refund final by tag, y shared
mk('A',save='A.src',**{**A,'find':B['find'].replace("(case c [f1 h] v)","h").replace("[f0 [f0 z]]","[f0 [f0 [f1 z]]]")})
