"""lay2.py: the 11,153 shape (r2-cross/x1..y5, found = headList) with its checks moved around the constant; every combination sized and priced"""
import itertools,sys
from mk import H
sys.path[:0]=[str(H.parent.parent/"lab"),str(H.parent.parent/"lab/r2")]; import uplc
T="[O (\\ r res (case [#equalsData r own] false (constr 1 res)))]"
K="[#unListData (data 82d87980d87a80)]"
OUTS="(case txr (\\ _ #headList))"
out=[]
for F,award,rest,eqo,key,tagp in itertools.product((0,1),("extra","null","id"),("early","late","ins","outs","K","L"),("pk","kp"),("dr","kt","ktag"),(0,)):
    DEFS="O (\\ k x (case [#unConstrData x] (\\ _ f (case f k)))) "+("F [O (\\ a _ a)] " if F else "")+"S (\\ t r (case [#unListData r] [(\\ p [p p]) (\\ s h u (case [t h] (case u [s s]) #headList))]))"
    g=lambda p,x: f"(case rest error {x})" if rest==p else x
    P="[#constrData tag [#mkCons w [#mkCons [O (\\ _ #headList) [S "+T+" "+g("ins","ins")+"]] "+g("K",K)+"]]]"
    srch="[S [#equalsData "+P+"] "+g("outs",OUTS)+"]"
    un=lambda b:"(case [#unConstrData [F w]] "+b+")" if F else "[O (\\ c _ (case [#unConstrData c] "+b+")) w]"
    if key=="dr": k="["+srch[1:-1]+" "+g("L",un("#dropList"))+"]"
    elif key=="kt": k=un("(\\ kt (case kt "+srch+"))")
    else: k=un("(\\ kt "+srch+")").replace("constrData tag","constrData kt")
    if key!="dr" and rest=="L": continue
    if key=="ktag" : 
        continue
    e=f"[#equalsData {k} poster]" if eqo=="kp" else f"[#equalsData poster {k}]"
    tl={"extra":"extra","null":"#nullList","id":"(\\ x x)"}[award]
    A="(\\ w "+("extra " if award=="extra" else "")+g("early","(case "+e+" "+g("late",tl)+")")+")"
    LE="[#lessThanEqualsInteger [#unIData {}] [#unIData [#headList dl]]]"
    R="(case "+LE.format("[F [F [F range]]]")+" tag)" if F else "[O [O [O (\\ st _ _ _ (case "+LE.format("st")+" tag))]] range]"
    s=f"(let ({DEFS}) [O [O (\\ ins txr cr (case cr (\\ red more (case more [O (\\ own opt _ (case opt [O [O (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g (case [#unMapData (case g [S [#equalsData poster]])] (\\ _ rest (case (case [#unConstrData red] (\\ tag fs (case fs {A} {R}))) error unit))))))]]))]))))]])"
    n="-".join(("F" if F else "noF",award,rest,eqo,key))
    b=uplc.bits(uplc.parse(s)); out.append((b//8+1,-(8-b%8),n)); (H/"lay"/f"UNSAFE-2-{n}.src").write_text(s+"\n")
out.sort(); print(*out[:12],sep="\n"); print(len(out))
