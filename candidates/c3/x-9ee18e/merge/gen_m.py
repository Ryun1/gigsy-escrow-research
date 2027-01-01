from gen import *
def ctx(body,names="cre dl _ _"): return f"[O [O (\\ ins tx cr (case cr (\\ red more (case more [O (\\ own opt _ (case opt [O [O (\\ {names} {body}"
SIGN='(case u [W [#equalsData cre]])'; MAP=f'[#unMapData {SIGN}]'
SIGN7='(case [#dropList 7 tx] [W [#equalsData cre]])'
def pay(k,w,tail,h=""): return f"[W [#equalsData [#constrData {k} [#mkCons {w} [#mkCons {VAL} {tail}]]]] {OUT}{h}]"
C1='[#unConstrData (case [#unConstrData w] (\\ _ #headList))]'
KEY=lambda tail:f"(case [#equalsData cre (case {C1} (\\ kt {pay('kt','w',tail)}))] #chooseList)"
TIME="[#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]]"
A=lambda t:f"(case fs (\\ w {KEY(t)}))"
R=f"[O [O [O (\\ s _ _ _ (case {TIME} (\\ _ _ fs)))]] rg]"
PATH=f"(case [#unConstrData red] (\\ tag fs (case tag {A(CON)} {R})))"
RALONE=f"(case [#dropList 6 tx] [O [O [O (\\ s _ _ _ (\\ u (case {TIME} [(\\ _ (case fs error unit)) {SIGN}])))]]])"
AALONE=f"(case [(case [#unMapData {SIGN7}] (\\ _ {A(CON)})) cre] error unit)"
put("m1","early split: nothing shared after the datum but the redeemer's opening and the two helpers",
 ctx(f"(case [#unConstrData red] (\\ tag fs (case tag {AALONE} {RALONE})))"))
put("m2","long prefix: signature and map shared, then two separate programs",
 ctx(f"(case [#dropList 6 tx] (\\ rg u (case [(case {MAP} (\\ _ {PATH})) cre] error unit)"))
put("m3","common suffix: the path first, signature and map last",
 ctx(f"(case [#dropList 6 tx] (\\ rg u (case [{PATH} [#tailList {MAP}] cre] error unit)"))
AW=f"(case [#unConstrData red] (\\ tag fs {A('[#mkCons [#constrData tag nil] cl]')}))"
RW=f"[O (\\ s _ (case {TIME} (\\ _ _ nil))) kind]"
put("m6","path chosen by one equality: the redeemer against the lower bound's own True, which is Constr 1 []",
 ctx(f"(case [#dropList 6 tx] [O [O (\\ kind cl _ u (case [(case {MAP} (\\ _ (case [#equalsData red [#headList cl]] {AW} {RW}))) cre] error unit)",names="cre dl nil _"))
# from best-10289's text
B=open("../../escrow/best-10289.src").read()
i=B.index("[O (\\ w [O"); j=B.index("(case tag red low)]"); inner=B[i+3:j].strip()
def bal(s,i):
    d=0
    for k in range(i,len(s)):
        d+=(s[k] in "([")-(s[k] in ")]")
        if d==0: return k+1
def down(ll): return f"(case (case fs (\\ _ _ fs) {ll}) {inner})"
q=B.index("(\\ tag (case [#unMapData"); q2=bal(B,q); M=f"(case {MAP} (\\ _ "
put("m5","best-10289, the way down chosen by the redeemer's fields as a list: they themselves, or the lower bound's when there are none",
 B[B.index("[O [O"):q]+f"(\\ tag fs [{M}{down('[#sndPair [#unConstrData low]]')})) fs])"+B[q2:])
# from s8-named
S=open("../../x-9f68e4/e4-sharing/s8-named.src").read(); S=S[S.index("(let"):]
a=S.index("(case tag [#equalsData cre"); a2=bal(S,a); old=S[a:a2]; p=old.index("[#equalsData [#constrData"); PAY=old[p:bal(old,p)]
open("UNSAFE-m4.src","w").write("; s8-named with one search for both paths: a refund looks for an output that passes the deadline's test, so any output does. UNSAFE: refuses a refund that pays nobody\n"+S[:a]+f"[#equalsData cre [W (case tag {PAY} (\\ _ [#lessThanInteger [#unIData [H dl]] [#unIData [H cs]]])) (case tx (\\ _ H)) cs]]"+S[a2:]+"\n")
p=S.index("[O (\\ w ("); p2=bal(S,p); w=S[p:p2]; body=w[3:bal(w,3)]
