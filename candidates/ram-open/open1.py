"""Openings outside `find` in ramosn's 221-byte exact design (credit: ramosn)."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
# lv: how lovelace is read; bind: how the lock's amount is held; fall: refund fallback; order: when each part is opened; late: time path; fl: flip-case helper; fun: where the lock is searched
OPT=dict(lv=("r","ada","out"),bind=("funded","lk","lkpart"),fall=("range","oa"),order=("cRPX","cPRX","cPXR","cRXP","cXRP","cXPR"),late=("cr","u"),fl=(0,1),fun=("in","early"),eq=(0,1),mark=("creator","red"),lpos=(0,1,2,3))
def build(o):
    H="#headList"; fl=o['fl']
    C=(lambda n,F:f"[fc {F}]") if fl else (lambda n,F:f"(\\ {n} (case {n} {F}))")   # function that cases its argument
    LV={"r":f"(\\ r [#lookupCoin $ $ [#unValueData [{H} r]]])","ada":"[#lookupCoin $ $]","out":f"[u (\\ _ r [#lookupCoin $ $ [#unValueData [{H} r]]])]"}[o['lv']]
    if o['lv']=="out": return None
    rd=(lambda x:f"[lov {x}]") if o['lv']=="r" else (lambda x:f"[lov [#unValueData [{H} {x}]]]")
    OUT="[find u own false ins]"
    eta=(lambda :"(\\ _ lov)") if o['lv']=="r" else (lambda :f"(\\ _ r {rd('r')})")
    if o['bind']=="funded": pre=lambda b:f"(let (funded [#lessThanEqualsInteger [u {eta()} {OUT}]]) {b})"; test=f"[funded {rd('r')}]"
    elif o['bind']=="lk": pre=lambda b:f"[u (\\ oa lk {b}) {OUT}]"; test=f"[#lessThanEqualsInteger {rd('lk')} {rd('r')}]"
    else: pre=lambda b:f"[u (\\ oa lk (let (funded [#lessThanEqualsInteger {rd('lk')}]) {b})) {OUT}]"; test=f"[funded {rd('r')}]"
    if o['bind']=="funded" and o['fall']=="oa": return None
    find=(f"(\\ K v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [K (\\ a b (case [#equalsData a v] (case b (case c (\\ p _ t [(\\ z (case [#equalsData [cr p] [cr z]] z)) (case t [s s])]) [s s])) (\\ _ (case c [{H} b] v))))])])")
    cr=f"[u (\\ a _ (case [#unConstrData a] (\\ tag (case tag {H} #listData))))]"
    late=f"(case [#unConstrData [cr range]] (\\ _ {H}))" if o['late']=="cr" else "[u (\\ x _ x) [cr range]]"
    X=f"[#lessThanEqualsInteger [#unIData {late}] [#unIData [{H} dl]]]"
    kk=f"(\\ j [u (\\ q r [j (case {test} {o['mark']} q)])])"
    A=f"[cr (case (case tag [#tailList txr] {X}) (case fields [find {kk}] {o['fall']}))]"; S="(case sg [find (\\ x x) creator true])"
    M=f"(case [#equalsData {S} {A}] unit)" if o['eq'] else f"(case [#equalsData {A} {S}] unit)"
    if o['fun']=="in": M=pre(M)
    # opening order: R redeemer, P purpose+datum, X dropList; the redeemer needs red, purpose needs more
    def go(seq):
        if not seq: return M
        x,r=seq[0],seq[1:]
        if x=="R": return f"(case [#unConstrData red] (\\ tag fields {go(r)}))"
        if x=="X": return f"(case [#dropList 6 txr] (\\ range sg {go(r)}))"
        b=go(r); g=f"[u [u (\\ creator dl _ _ _ {b})]]"
        if o['fun']=="early": return f"(case more [u (\\ own dt {pre('(case dt '+g+')')})])"
        return f"(case more [u (\\ own {C('dt',g)})])" if fl else f"(case more [u (\\ own dt (case dt {g}))])"
    body=go(o['order'][1:])
    L=lambda i,b:f"(let (lov {LV}) {b})" if o['lpos']==i else b
    b=f"[u [u (\\ ins txr {C('ctxr','(\\ red more '+body+')')})]]"
    b=L(0,b); b=f"(let (find {find}) {b})"; b=L(1,b); b=f"(let (cr {cr}) {b})"; b=L(2,b)
    un="(\\ k x (case [#unConstrData x] (\\ _ [fc k])))" if fl else "(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
    b=f"(let (u {un}) {b})"
    if fl: b=f"(let (fc (\\ k l (case l k))) {b})"
    return L(3,b) if o['lv']!="out" else None
def do(vs):
    o=dict(zip(OPT,vs)); s=build(o)
    if s is None: return None
    t=named(uplc.parse(s)); rt=runtime(comp(t))
    if rt is None: return ("FAIL",o)
    b=bitsof(t); return (award(b,rt),b,round(rt,1),o,s)
def main(out_):
    R=[r for r in map(do,itertools.product(*OPT.values())) if r]; F=[r for r in R if r[0]=="FAIL"]; R=sorted((r for r in R if r[0]!="FAIL"),key=lambda r:(r[0],r[1])); print(len(R),"priced",len(F),"fail"); S=suite(300,5)
    sh=lambda r:(f"{r[0]:.1f} smooth {5.5*r[1]+r[2]:.1f}",r[1],r[2],[f"{k}={v}" for k,v in r[3].items() if v!=OPT[k][0]])
    seen=set()
    for r in R:
        if (r[1],r[2]) in seen: continue
        seen.add((r[1],r[2])); f=comp(named(uplc.parse(r[4]))); print(*sh(r),'diffs',sum(allowed(f,c)!=w for c,w in S))
        if len(seen)>9: break
    print('smooth'); seen=set()
    for r in sorted(R,key=lambda r:5.5*r[1]+r[2]):
        if (r[1],r[2]) not in seen: seen.add((r[1],r[2])); print(*sh(r))
        if len(seen)>9: break
    print('min bits',R and min(r[1] for r in R),'min rt',min(r[2] for r in R)); open(out_,'w').write(R[0][4]+"\n")
if __name__=="__main__": main('candidates/ram-open/open1-best.src')
