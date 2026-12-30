import warnings; warnings.filterwarnings('ignore')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from t2 import *
K=r"(\ _ (\ x x))"
stepR=r"(case [#equalsData [k h] v] [r h (case t [s s])] h)"
chk=r"(\ h z (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 [f1 z]]]] z))"
mk('R: flag -> continuation r, found=h',**{**A,'find':r"(\ k v r raw _ "+W.replace('{step}',stepR)+")",
 'own':"[f1 [f1 (case ins [find f0 [f0 purpose] "+chk+"])]]",'sig':r"(case signers [find (\ x x) [f0 datum] "+K+"])",
 'X':A['X'].replace("(case fields [find {P}] {sel})",r"(case fields (\ winner more (case more error [find {P} winner "+K+"])) range)")})
Af=B['find'].replace("(case c [f1 h] v)","h").replace("[f0 [f0 z]]","[f0 [f0 [f1 z]]]")
mk('Y: refund returns range, y shared',**{**A,'find':Af,'X':A['X'].replace('{le}','false'),
 'final':r"(let (y {X}) (case [#equalsData y {sig}] (case tag unit (case [#lessThanEqualsInteger [#unIData y] [#unIData [f1 datum]]] unit))))"})
mk('outputs by dropList 2',X=B['X'].replace(r"(case ins (\ _ #tailList))","[#dropList 2 ins]"))
