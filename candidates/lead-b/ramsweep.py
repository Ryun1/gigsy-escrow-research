"""Our tricks applied to ramosn's 221-byte exact design (credit: ramosn): free choices swept together."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
OPT=dict(crr=("let","in"),hd=(0,1),adapos=(0,1,2,3),red=(0,1),fin=("cr","u"),fund=("u","t"),mark=("creator","red"),fall=("range","own"),chk=("n","unit","false"),dl=("ld","case"),drop=("txr","ins"),outs=("tail","case"),un=("fs","drop"),order=(0,1))
def build(o):
    H="hd" if o['hd'] else "#headList"
    un=f"(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))" if o['un']=="fs" else f"(\\ k x (case (case [#unConstrData x] #dropList) k))"
    ada="(let (ada [#lookupCoin $ $]) "
    EQ="[#equalsData [cr p] [cr z]]"
    chk={"n":f"(case {EQ} z)","unit":f"(case (case {EQ} unit) z)","false":f"(case (case {EQ} false) z)"}[o['chk']]
    find=(f"(\\ K v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [K (\\ a b (case [#equalsData a v] (case b (case c (\\ p _ t [(\\ z {chk}) (case t [s s])]) [s s])) (\\ _ (case c [{H} b] v))))])])")
    cr=f"[u (\\ a _ (case [#unConstrData a] (\\ tag (case tag {H} #listData))))]"
    late=f"(case [#unConstrData [cr range]] (\\ _ {H}))" if o['fin']=="cr" else f"[u (\\ x _ x) [cr range]]"
    dl=f"[{H} dl]"
    outs="[#tailList txr]" if o['outs']=="tail" else "(case txr (\\ _ #dropList 0))" if 0 else "(case txr (\\ _ t2 [(\\ q q) t2]))" if 0 else "[#dropList 1 txr]"
    F="[#lessThanEqualsInteger [ada [#unValueData "+(f"[u (\\ _ {H}) [find u own false ins]]")+"]]]"
    X=f"[#lessThanEqualsInteger [#unIData {late}] [#unIData {dl}]]"
    if o['fund']=="t": return None
    core_=(f"(let (funded {F}) (case [#equalsData [cr (case (case tag {outs} {X}) (case fields [find (\\ j [u (\\ q r [j (case [funded [ada [#unValueData [{H} r]]]] {o['mark']} q)])])] {o['fall']}))] (case sg [find (\\ x x) creator true])] unit))")
    if o['adapos']==3: core_=ada+core_+")"
    b=f"(case [#dropList 6 txr] (\\ range sg {core_}))"
    if not o['red']: b=f"(case [#unConstrData red] (\\ tag fields {b}))"
    if o['adapos']==2: b=ada+b+")"
    b=f"(case dt [u [u (\\ creator dl _ _ _ {b})]])"
    b=f"(case more [u (\\ own dt {b})])"
    if o['red']: b=f"(case [#unConstrData red] (\\ tag fields {b}))"
    b=f"(case ctxr (\\ red more {b}))"
    if o['adapos']==1: b=ada+b+")"
    b=f"[u [u (\\ ins txr ctxr {b})]]"
    if o['adapos']==0: b=ada+b+")"
    if o['order']==0: b=f"(let (cr {cr}) (let (find {find}) {b}))"
    else: return None
    b=f"(let (u {un}) {b})"
    return f"(let (hd #headList) {b})" if o['hd'] else b
def do(vs):
    o=dict(zip(OPT,vs))
    if o['crr']=="in": return None
    s=build(o)
    if s is None: return None
    t=named(uplc.parse(s)); rt=runtime(comp(t))
    if rt is None: return ("FAIL",o)
    b=bitsof(t); return (award(b,rt),b,round(rt,1),o,s)
if __name__=="__main__":
    R=[r for r in map(do,itertools.product(*OPT.values())) if r]; F=[r for r in R if r[0]=="FAIL"]; R=sorted((r for r in R if r[0]!="FAIL"),key=lambda r:(r[0],r[1])); print(len(R),len(F),F[:1]); S=suite(400,5)
    for r in R[:12]: f=comp(named(uplc.parse(r[4]))); print(f"{r[0]:.1f}",r[1],r[2],[f"{k}={v}" for k,v in r[3].items() if v!=OPT[k][0]],'diffs',sum(allowed(f,c)!=w for c,w in S))
    print("smooth"); [print(f"{5.5*r[1]+r[2]:.1f}",f"{r[0]:.1f}",r[1],r[2],[f"{k}={v}" for k,v in r[3].items() if v!=OPT[k][0]]) for r in sorted(R,key=lambda r:5.5*r[1]+r[2])[:8]]
    open('candidates/lead-b/ramsweep-best.src','w').write(R[0][4]+"\n")
