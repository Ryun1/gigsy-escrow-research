"""Hand variants on the 13,183 opener program (g3.src) and on the base (no op)."""
import sys; sys.path[:0]=["../../lab"]; import cost,uplc,gen3
from pathlib import Path
def r(s,*ab):
    for a,b in zip(ab[::2],ab[1::2]):
        assert s.count(a),a; s=s.replace(a,b)
    return s
B=Path("../lead-b/zero-best.src").read_text(); G=Path("g3.src").read_text(); o=dict(op="case",f0="d",f1="op",out="op",pur="f",dat="let",ada=2,miss="unit",order="ofg",fpos=0,lov=0); P=gen3.prog(o); V={}
C0=lambda x:f"(case [#unConstrData {x}] (\\ _ #headList))"; C1=lambda x:f"[#headList (case [#unConstrData {x}] (\\ _ #tailList))]"
def inline(s,name,f):
    "replace every [name X] by f(X)"
    while (i:=s.find(f"[{name} "))>=0:
        j=i+len(name)+2; d=0; k=j
        while True:
            if s[k] in "([": d+=1
            if s[k] in ")]":
                if d==0: break
                d-=1
            k+=1
            if d==0 and s[k] in " ]" : break
        s=s[:i]+f(s[j:k])+s[k+1:]
    return s
F0,F1=gen3.F0,gen3.F1D
nof=r(B,"f0 "+F0+" ","","f1 "+F1+" ","","[find f0 ","[find KEY "); V["none-inline"]=inline(inline(nof,"f1",C1),"f0",C0).replace("KEY",F0)
V["nof1-inline"]=inline(r(B,"f1 "+F1+" ",""),"f1",C1)
# only op, no f0/f1 names
g=r(G,"f0 "+F0+" ","","f1 [op (\\ _ #headList)] ","","[find f0 ","[find KEY "); V["op-only"]=inline(inline(g,"f1",lambda x:f"[op (\\ _ #headList) {x}]"),"f0",lambda x:f"[op (\\ a _ a) {x}]").replace("KEY","[op (\\ a _ a)]")
# f0 kept, f1 only through op at each use
V["nof1-op"]=inline(r(G,"f1 [op (\\ _ #headList)] ",""),"f1",lambda x:f"[op (\\ _ #headList) {x}]")
# purpose handed straight to find: [op [find f0] purpose]: the flag is then the list [Some datum]; branch 0 drops its two arguments
V["ref-by-op"]=r(P,"[find f0 [f0 purpose] false inputs ins]","[op [find f0] purpose inputs ins]","(case c [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] unit)","(case c (\\ _ _ [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]]) unit)","(case c [f1 h] v)","(case c (\\ _ _ [f1 h]) v)")
# credential-of-output accessor
V["base-cred"]=r(B,"find (\\ k v","cr (\\ o [f0 [f0 o]]) find (\\ k v","[f0 [f0 [f1 h]]]","[cr [f1 h]]","[f0 [f0 z]]","[cr z]","[f0 [f0 [f0 range]]]","[cr [f0 range]]")
V["op-cred"]=r(G,"find (\\ k v","cr (\\ o [f0 [f0 o]]) find (\\ k v","[f0 [f0 [f1 h]]]","[cr [f1 h]]","[f0 [f0 z]]","[cr z]","[f0 [f0 [f0 range]]]","[cr [f0 range]]")
# element opened once inside find by a per-list opener k h K (signers: \x j. j x x)
flip=r(G,"(\\ s h t (case [#equalsData [k h] v] [(\\ z","(\\ s h t [k (\\ key r (case [#equalsData key v] [(\\ z","(case c [f1 h] v)))]","(case c [#headList r] v))) h])]","[f1 h]","[#headList r]","[find f0 ref","[find op ref","(\\ x x)","(\\ j x [j x x])",
  "[op (\\ a q (case [funded [ada [#unValueData [#headList q]]]] red a))]","(\\ j [op (\\ a q [j (case [funded [ada [#unValueData [#headList q]]]] red a) q])])")
V["open-in-loop"]=flip
if __name__=="__main__":
    for n,s in V.items():
        f=f"v-{n}.src"; open(f,"w").write(s if s.endswith("\n") else s+"\n")
        try: x=cost.score(cost.load(f)); print(n,x["award"],x["bytes"],x["bits"],round(x["steps"],1))
        except Exception as e: print(n,type(e).__name__,e)
