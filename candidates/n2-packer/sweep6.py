"""Sweep of the free choices around p6 (refund = award's payout test applied to the datum). Exact bits and steps, quick suite on the best."""
import sys, itertools; sys.path.insert(0,'candidates/auto')
from core import *
OPT=dict(miss=("n","false","unit"),order=tuple(itertools.permutations(("f0","f1","find"))),low=(0,1,2,3,4),own=(0,1),ada=(0,1,2),zero=("zero","tag"),sel=(0,1),swap=(0,),eswap=(0,),hd=(0,1),fcu=(0,1),ctx=(0,1))
def build(o):
    H="hd" if o['hd'] else "#headList"
    a,b="[f0 [f0 [f1 h]]]","[f0 [f0 z]]"; E=f"[#equalsData {b} {a}]" if o['eswap'] else f"[#equalsData {a} {b}]"
    M={"n":f"(case c (case {E} z) z)","false":f"(case (case c {E} false) z)","unit":f"(case (case c {E} unit) z)"}[o['miss']]
    d=dict(f0=f"(\\ x (case [#unConstrData x] (\\ _ {H})))",f1=f"(\\ x [{H} (case [#unConstrData x] (\\ _ #tailList))])",
      find=f"(\\ raw _ v c k [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {M}) (case t [s s])] (case c [f1 h] v)))])")
    LOV={0:"(\\ v [#lookupCoin $ $ [#unValueData v]])",1:"[(\\ a v [a [#unValueData v]]) [#lookupCoin $ $]]",2:"(\\ v [ada [#unValueData v]])"}[o['ada']]
    OWN="[(case ins find) [f0 purpose] false f0]"; ST="[f0 [f0 [f0 range]]]"
    LK=f"(case fields (\\ _ _ [f1 own]) {ST})" if o['own'] else f"[(case fields (\\ _ _ f1) (\\ _ {ST})) {OWN}]"
    K=(lambda f:f"(\\ o (case [{f} [conv [f1 o]]] tx [f0 o]))")
    FU=f"[#lessThanEqualsInteger [conv {LK}]]"
    KK=f"[(\\ fu {K('fu')}) {FU}]" if o['fcu'] else K('funded')
    OUT="(case (case ins (\\ _ #tailList)) find)"
    X=f"(case fields {OUT} (\\ k [k datum]))" 
    S=f"[(case signers find) [f0 datum] true (\\ x x)]"; key=f"[#constrData {o['zero']} [#mkCons {S} nil]]"
    if o['sel']: A=f"[f0 (case fields [{OUT} ] [K datum])]"; return None
    A=f"[f0 [{X} {KK}]]"
    b=f"(case [#equalsData {key} {A}] unit)" if o['swap'] else f"(case [#equalsData {A} {key}] unit)"
    lets=[("conv",f"(case tag {LOV} #unIData)"),("datum","[f0 [f1 purpose]]")]
    if o['ada']==2: lets.insert(0,("ada","[#lookupCoin $ $]"))
    tail=([("own",OWN)] if o['own'] else [])+([] if o['fcu'] else [("funded",FU)])
    if o['low']==4 : lets=lets[::-1] if o['ada']!=2 else [lets[2],lets[0],lets[1]]
    # low 0: all inside; 1: conv outside the range split; 2: conv outside the tx split; 3: datum outside both
    def let(l,b): return f"(let ({' '.join(n+' '+e for n,e in l)}) {b})" if l else b
    c=[x for x in lets if x[0]!="datum"]; D=[x for x in lets if x[0]=="datum"]
    inn,mid,outr=(lets,[],[]) if o['low'] in(0,4) else (D,c,[]) if o['low']==1 else (D,[],c) if o['low']==2 else (c,[],D)
    b=let(inn+tail,b); b=f"(case [#dropList 7 ins] (\\ range signers {b}))"; b=let(mid,b)
    b=f"(case [#unConstrData {'[f0 ctx]' if o['ctx'] else 'tx'}] (\\ zero ins {b}))".replace(" tx [f0 o]"," [f0 ctx] [f0 o]" if o['ctx'] else " tx [f0 o]"); b=let(outr,b)
    b=f"(case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields {b}))))"
    b=f"(case (case [#unConstrData ctx] (\\ _ #tailList)) (\\ red more {b}))" if o['ctx'] else f"(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more {b}))))"
    names=(["hd"] if o['hd'] else [])+list(o['order']); d['hd']="#headList"
    return f"(\\ ctx (let ({' '.join(n+' '+d[n] for n in names)}) {b}))"
def do(vs):
    o=dict(zip(OPT,vs))
    if o['sel'] or o['order'].index('find')<2: return None
    s=build(o); t=named(uplc.parse(s)); rt=runtime(comp(t))
    if rt is None: return ("FAIL",o)
    b=bitsof(t); return (award(b,rt),b,round(rt,1),{k:x for k,x in o.items() if x not in (0,"n")},s)
if __name__=="__main__":
    R=[r for r in map(do,itertools.product(*OPT.values())) if r]
    F=[r for r in R if r[0]=="FAIL"]; R=sorted((r for r in R if r[0]!="FAIL"),key=lambda r:r[0]); print(len(R),"valid",len(F),"fail",F[:1])
    S=suite(400,5)
    for r in R[:8]:
        f=comp(named(uplc.parse(r[4]))); print(f"{r[0]:.1f}",*r[1:4],'diffs',sum(allowed(f,c)!=w for c,w in S))
    print("smallest"); [print(f"{r[0]:.1f}",*r[1:4]) for r in sorted(R,key=lambda r:r[1])[:4]]
    open("candidates/n2-packer/p6-best.src","w").write(R[0][4]+"\n")
