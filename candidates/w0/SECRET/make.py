from pathlib import Path
D=Path(__file__).parent; B=(D/"../x0/../../x0/base-11038.src").resolve()
B=(D.parents[1]/"x0/base-11038.src").read_text()
def rep(s,*prs):
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
def out(n,s): (D/n).write_text(s)
# ---- plant 3: search takes a function k and gives it the matching item
HL="(\\ _ #headList)"
DEF=("(search (\\ test raw ","(search (\\ k test raw "); HIT=("(case t [s s]) #headList)","(case t [s s]) [k h])")
SIG=("[search [#equalsData poster]]","[search "+HL+" [#equalsData poster]]"); PAY=("[search [#equalsData [#constrData kt","[search "+HL+" [#equalsData [#constrData kt")
T1="[open (\\ r res (case [#equalsData r own] false (constr 1 res)))]"; T0="[open (\\ r _ [#equalsData r own])]"; K0="[open "+HL+"]"
def p3(k,t): return rep(B,DEF,HIT,SIG,PAY,("[search "+T1,"[search "+k+" "+t))
out("plant-blind3.src",p3(K0,T0)); out("p3-step1.src",p3(HL,T1))
out("UNSAFE-p3-test-only.src",p3(K0,T1)); out("UNSAFE-p3-k-only.src",p3(HL,T0))
# ---- plant 4
END="(case [(case [#unMapData"; TAIL=" range] error unit)"
AW="poster] #chooseList)"; RF=" fields))]]])"
def p4(shared,feed,aw,refend):
    """shared: one ending for both; feed: range handed in from outside; aw: award's ending; refend: refund's result"""
    r=rep(B,(AW,"poster] "+aw+")"),(RF," "+refend+"))"+("]]])" if feed else "]] range])")))
    if not feed: r=rep(r,(END,"(case (case [#unMapData"),(TAIL," error unit)"))
    if not shared: r=rep(r,("(case (case [#unMapData","(case [#unMapData"),(" error unit))))]]))]))))]])",")))]]))]))))]])"))
    return r
OWNEND="(case fields error unit)"
def p4b(shared,aw,refend):
    """range always handed in from outside (p3 already tests that)"""
    r=rep(B,(AW,"poster] "+aw+")"),(RF," "+refend+"))]]])"))
    if not shared: r=rep(r,(END,"[(case [#unMapData"),(TAIL," range]"))
    return r
N="(\\ ft rt rg (case rt error (case ft error unit)))"; M="(\\ ft rt rg (case rt error ft))"; W="(\\ ft rt rg (case ft error rt))"
out("plant-blind4.src",p4b(0,N,OWNEND)); out("p4-step1.src",p4b(1,M,"fields")); out("p4-step2.src",p4b(1,W,"fields")); assert p4b(1,"#chooseList","fields")==B
out("UNSAFE-p4-award-only.src",p4b(1,M,OWNEND)); out("UNSAFE-p4-refund-only.src",p4b(1,N,"fields"))
