"""ramosn's 221-byte exact design (credit: ramosn) with one lovelace reader over an output's remaining fields, plus free choices."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
OPT=dict(lov=("r","ada","in"),pos=(0,1,2,3,4,5,6),fin=("cr","u"),mark=("creator","red"),hd=(0,1),fund=("let","res"),redpos=(0,1),dl=(0,1),fpos=(0,1),k=(0,1))
def build(o):
    H="hd" if o['hd'] else "#headList"
    LOV=f"(\\ r [#lookupCoin $ $ [#unValueData [{H} r]]])" if o['lov']=="r" else f"[(\\ ada r [ada [#unValueData [{H} r]]]) [#lookupCoin $ $]]"
    if o['lov']=="in": return None
    lt=lambda i,b: f"(let (lov {LOV}) {b})" if o['pos']==i else b
    ret=f"(case c [{H} b] v)"
    find=(f"(\\ K v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [K (\\ a b (case [#equalsData a v] (case b (case c (\\ p _ t [(\\ z (case [#equalsData [cr p] [cr z]] z)) (case t [s s])]) [s s])) (\\ _ {ret})))])])")
    cr=f"[u (\\ a _ (case [#unConstrData a] (\\ tag (case tag {H} #listData))))]"
    late=f"(case [#unConstrData [cr range]] (\\ _ {H}))" if o['fin']=="cr" else f"[u (\\ x _ x) [cr range]]"
    X=f"[#lessThanEqualsInteger [#unIData {late}] [#unIData "+("dl" if o['dl'] else f"[{H} dl]")+"]]"
    OWN="[u (\\ _ lov) [find u own false ins]]"
    TEST="[funded [lov r]]" if o['fund']=="let" else "[#lessThanEqualsInteger lk [lov r]]"
    kk=f"(\\ j [u (\\ q r [j (case {TEST} {o['mark']} q)])])"
    MAIN=f"(case [#equalsData [cr (case (case tag [#tailList txr] {X}) (case fields [find {kk}] range))] (case sg [find (\\ x x) creator true])] unit)"
    b=(f"(let (funded [#lessThanEqualsInteger {OWN}]) {MAIN})" if o['fund']=="let" else f"(let (lk {OWN}) {MAIN})")
    b=lt(6,b)
    b=f"(case [#dropList 6 txr] (\\ range sg {b}))"
    b=lt(5,b)
    if not o['redpos']: b=f"(case [#unConstrData red] (\\ tag fields {b}))"
    b=lt(4,b)
    if o['dl']: b=f"(case dt [u [u (\\ creator dls _ _ _ (case dls (\\ dl _ {b})))]])"
    else: b=f"(case dt [u [u (\\ creator dl _ _ _ {b})]])"
    b=f"(case more [u (\\ own dt {b})])"
    if o['redpos']: b=f"(case [#unConstrData red] (\\ tag fields {b}))"
    b=lt(3,f"(case ctxr (\\ red more {b}))")
    b=f"[u [u (\\ ins txr ctxr {b})]]"
    if o['fpos']: b=f"(let (find {find}) {lt(2,b)})"; b=lt(1,b)
    else: b=lt(2,b); b=f"(let (find {find}) {b})"; b=lt(1,b)
    b=f"(let (cr {cr}) {b})"; b=lt(0,b)
    b=f"(let (u (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) {b})"
    return f"(let (hd #headList) {b})" if o['hd'] else b
def do(vs):
    o=dict(zip(OPT,vs)); s=build(o)
    if s is None: return None
    t=named(uplc.parse(s)); rt=runtime(comp(t))
    if rt is None: return ("FAIL",o)
    b=bitsof(t); return (award(b,rt),b,round(rt,1),o,s)
if __name__=="__main__":
    R=[r for r in map(do,itertools.product(*OPT.values())) if r]; F=[r for r in R if r[0]=="FAIL"]; R=sorted((r for r in R if r[0]!="FAIL"),key=lambda r:(r[0],r[1])); print(len(R),len(F),F[:1]); S=suite(400,5)
    sh=lambda r:(f"{r[0]:.1f} smooth {5.5*r[1]+r[2]:.1f}",r[1],r[2],[f"{k}={v}" for k,v in r[3].items() if v!=OPT[k][0]])
    for r in R[:8]: f=comp(named(uplc.parse(r[4]))); print(*sh(r),'diffs',sum(allowed(f,c)!=w for c,w in S))
    [print(*sh(r)) for r in sorted(R,key=lambda r:5.5*r[1]+r[2])[:6]]
    open('candidates/lead-b/ram2-best.src','w').write(R[0][4]+"\n")
