"""Hand-made shared repairs: one term that closes several holes."""
from lib import *; import gen
F="f0 (\\ x (case [#unConstrData x] (\\ _ #headList))) f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
def wrap(lets,inner,end,find):
    return f"""(\\ ctx (let ({F} {find})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers
 (let ({inner}) {end})))))))))))))))"""
def find(E,ret="h"): return f"find (\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case (case c {E} unit) z)) (case t [s s])] {ret}))])"
EK="[#equalsData [f0 [f0 [f1 h]]] [f0 [f0 [f1 z]]]]"; EA="[#equalsData [f0 [f1 h]] [f0 [f1 z]]]"
SIG="(case signers [find (\\ x x) [f0 datum] true])"
LE="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]"
own="[f1 [f1 (case ins [find f0 [f0 purpose] false])]]"
FUND=f"ada [#lookupCoin $ $] datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger [ada [#unValueData {own}]]]"
OK="[funded [ada [#unValueData [f1 o]]]]"
CUT=lambda v:f"[#unValueData [#mapData [#mkCons [#headList [#unMapData {v}]] [#mkNilPairData unit]]]]"
V={}
# R x = Constr 0 [x]: redeemer guard (tag, one field, not empty) and exact self-award in one function
R="R (\\ x [#constrData zero [#mkCons x nil]])"
for nm,E in (("K",EK),("A",EA)):
    key=f"(\\ o (case {OK} purpose [R [f0 o]]))"
    V[f"R-tagtop-{nm}"]=wrap("",f"{R} {FUND} me [R {SIG}]",f"(case tag (case [#equalsData [f0 [f0 (case {gen.OUT} [find {key} red true])]] me] unit) (case {LE} (case fields error unit)))",find(E))
    V[f"R-fused-{nm}"]=wrap("",f"{R} {FUND}",f"(case [#equalsData [f0 [f0 (case tag (case {gen.OUT} [find {key} red true]) (case {LE} (case fields error range)))]] [R {SIG}]] unit)",find(E))
# token cut on top of the contains combinations
for seed in ("CKSVX0","CKFVX0","CASVX0","CAFVX0","COSNX0"):
    s=(H/f"UNSAFE-m-{seed}.src").read_text(); i=s.index("locked [#unValueData ")+len("locked "); j=s.index("])",s.index("find f0")); 
    d=0
    for j in range(i,len(s)):
        d+=(s[j] in "([")-(s[j] in ")]")
        if d==0: break
    v=s[i+len("[#unValueData "):j]; V["cut-"+seed]=s[:i]+CUT(v)+s[j+1:]
for n,s in V.items():
    try: p=price(s)
    except Exception as e: print(n,type(e).__name__,e); continue
    if p[0] is None: print(n,"FAILS",p[1]); continue
    (H/f"{'UNSAFE-' if p[1] or p[2] else ''}s-{n}.src").write_text(s+"\n"); print(n,p[0][0],p[0][1],"B",p[0][2],"exec",p[0][0]-44*p[0][1],p[1],p[2],flush=True)
