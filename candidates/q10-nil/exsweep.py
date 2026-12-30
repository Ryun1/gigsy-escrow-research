"""Exact-only joint sweep: 217 structure with the listData credential check, over structural options and let orders. One process."""
import sys, itertools; sys.path.insert(0,'candidates/q10-nil')
from m import *
LE="#lessThanEqualsInteger"; R=[]
OPT=dict(ctx=(0,1),held=("funded","own"),lov=(0,1),ff=("","c","r","cr"),hd=(0,1),miss=(0,1),dl=(0,1),chk=("list","inl","hdtl"),fall=("purpose","range"))
DEP=dict(hd=(),f0=("hd",),f1=("hd",),ff=("f0",),ada=("f1",),find=("f0","f1","ff"))
def build(o,order):
    H="hd" if o['hd'] else "#headList"
    two=lambda u:(lambda e:f"[ff {e}]") if u in o['ff'] else (lambda e:f"[f0 [f0 {e}]]")
    L=(lambda e:f"[ada {e}]") if o['lov'] else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    EQ=f"[#equalsData {two('c')('[f1 h]')} {two('c')('z')}]"
    M=f"(case (case c {EQ} false) z)" if o['miss'] else f"(case c (case {EQ} z) z)"
    d=dict(hd="#headList",f0=f"(\\ x (case [#unConstrData x] (\\ _ {H})))",f1=f"(\\ x [{H} (case [#unConstrData x] (\\ _ #tailList))])",ff="(\\ x [f0 [f0 x]])",
      ada="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if o['lov'] else "[#lookupCoin $ $]",
      find=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {M}) (case t [s s])] (case c [f1 h] v)))])")
    dat="datum" if o['dl'] else "[f0 [f1 purpose]]"; mark="datum" if o['dl'] else "red"
    X="(case ins [find f0 [f0 purpose] false])"; fall=o['fall']
    if o['held']=="own": K=f"(\\ o (case [{LE} {L('own')} {L('o')}] {mark} [f0 o]))"; hold=f"own {X}"; fall="own"
    else: K=f"(\\ o (case [funded {L('o')}] {mark} [f0 o]))"; hold=f"funded [{LE} {L(X)}]"
    W=f"(case (case tag (case ins (\\ _ #tailList)) [{LE} [#unIData {two('r')('[f0 range]')}] [#unIData [f1 {dat}]]]) (case fields [find {K}] {fall}))"
    A={"list":f"(case [#unConstrData [f0 {W}]] (\\ q (case q {H} #listData)))",
       "inl":f"(case [#unConstrData [f0 {W}]] (\\ q l (case q [{H} l] red)))",
       "hdtl":f"(case (case [#unConstrData [f0 {W}]] #dropList) (\\ h _ h) red)"}[o['chk']]
    b=f"(case [#equalsData {A} (case signers [find (\\ x x) [f0 {dat}] true])] unit)"
    b=f"(let ({'datum [f0 [f1 purpose]] ' if o['dl'] else ''}{hold}) {b})"
    b=f"(case [#unConstrData red] (\\ tag fields (case [#unConstrData {'[f0 ctx]' if o['ctx'] else 'tx'}] (\\ _ ins (case [#dropList 7 ins] (\\ range signers {b}))))))"
    b=f"(case more (\\ purpose _ {b}))"
    b=f"(case (case [#unConstrData ctx] (\\ _ #tailList)) (\\ red more {b}))" if o['ctx'] else f"(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more {b}))))"
    return f"(\\ ctx (let ({' '.join(n+' '+d[n] for n in order)}) {b}))"
fails=0
for vs in itertools.product(*OPT.values()):
    o=dict(zip(OPT,vs))
    if o['held']=="own" and o['fall']!="purpose": continue
    names=(["hd"] if o['hd'] else [])+["f0","f1"]+(["ff"] if o['ff'] else [])+["ada","find"]; rt=None
    for p in itertools.permutations(names):
        if any(q in names and p.index(q)>p.index(n) for n in names for q in DEP[n] if not(n=="ada" and not o['lov'])): continue
        s=build(o,p); t=named(uplc.parse(s))
        if rt is None:
            rt=runtime(comp(t))
            if rt is None: fails+=1; break
        b=bitsof(t); R.append((award(b,rt),b,round(rt,1),{k:x for k,x in o.items() if x not in (0,"")},' '.join(p),s))
R.sort(key=lambda r:r[0]); print(len(R),"valid",fails,"fail"); seen=set()
for r in R:
    k=str(r[3])
    if k in seen: continue
    seen.add(k); f=comp(named(uplc.parse(r[5]))); print(f"{r[0]:.1f}",*r[1:5],"diffs",sum(allowed(f,c)!=w for c,w in S))
    if len(seen)>7: break
print("smallest",[r[:4] for r in sorted(R,key=lambda r:(r[1],r[2]))[:2]])
Path("candidates/q10-nil/exsweep-best.src").write_text(R[0][5]+"\n")
