"""Writes every layout of this folder. Run: ../../../../.venv/bin/python gen.py"""
from pathlib import Path
D=Path(__file__).resolve().parent; F={}
W=r"(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))"
O=r"(\ k x (case [#unConstrData x] (\ _ fs (case fs k))))"
O2=r"(\ k x (case [#unConstrData x] (\ _ fs (case fs k k))))"
CON="[#unListData (data 82d87980d87a80)]"; OUTS=r"(case tx (\ _ #headList))"; DL="[#unIData [#headList dl]]"
V=r"[O (\ _ #headList) [W [O (\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
MAP="[#unMapData (case u [W [#equalsData cre]])]"
def prog(rng,body,w=W,o=O,own=True):
    return (f"(let (W {w} O {o}) [O [O (\\ ins tx cr (case cr (\\ red more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl nil _ (case [#dropList 6 tx] {rng.replace('@',body)}))]]))]))))]])")
LOW=r"[O (\ low _ u @)]"; RG=r"(\ rg u @)"; EXT=r"[O [O (\ ext closed _ u @)]]"
def pay(kt,C): return f"[W [#equalsData [#constrData {kt} [#mkCons w [#mkCons {V} {C}]]]] {OUTS}]"
ND=lambda t,e: f"[#mkCons [#constrData {t} {e}] closed]"
def tail(d): return f"(case (case [#unConstrData red] (\\ tag (case {MAP} (\\ _ {d})))) error unit)"
less=lambda x: f"[#lessThanEqualsInteger [#unIData {x}] {DL}]"
KEY=lambda C,x='c': f"(case [#unConstrData {x}] (\\ kt {pay('kt',C)}))"
F['ref']=prog(LOW,tail(rf"[O (\ w [O (\ c _ (case (case tag [#equalsData cre {KEY(CON)}] {less('c')}) #chooseList)) w]) (case tag red low)]"))
# seed 2: one comparison for both paths. The refund's time never equals the poster's key, so the equality runs always and the time test only has to fail
F['eq-m1']=prog(LOW,tail(rf"[O (\ w [O (\ c _ (case [#equalsData cre (case tag {KEY(CON)} (case {less('c')} c))] #chooseList)) w]) (case tag red low)]"))
F['eq-s8']=prog(RG,tail(rf"[O (\ w [O (\ c _ (case [#equalsData cre (case [#unConstrData c] (\ kt (case tag {pay('kt',CON)} (\ cs (case {less('[#headList cs]')} c)))))] #chooseList)) w]) (case tag red rg)]"))
# seed 3: the tag used three times: start, what to take out, which test
F['pick2']=prog(RG,tail(rf"[O (\ w [O (\ c _ (case [(case tag [#equalsData cre] (\ v {less('v')})) (case [#unConstrData c] (\ kt (case tag {pay('kt',CON)} #headList)))] #chooseList)) w]) (case tag red rg)]"))
# one opening of the last record for both, the start chosen by the redeemer's fields; leftover fields proved in NoDatum's place
A=lambda end: f"(case [#equalsData cre {KEY(ND('tag','e'))}] {end})"
B=f"(case {less('c')} fs)"
K=lambda end: rf"(\ w e [O (\ c _ (case tag {A(end)} {B})) w])"
U=lambda x: rf"(case [#unConstrData red] (\ tag fs {x}))"
F['skip-k']=prog(EXT,rf"(case [{U('[(\\ k (case fs k [k ext])) '+K('#tailList')+']')} {MAP}] error unit)")
F['skip-u']=prog(EXT,rf"(case [{U('(case (case tag fs unit) '+K('(\\ _ #tailList)')+')')} ext {MAP}] error unit)")
F['skip-o']=prog(EXT,rf"(case [{U('[O '+K('(\\ _ #tailList)')+' red]')} ext {MAP}] error unit)",o=O2)
# the same with the good answers opposite: a wrong answer meets the other path's ending with the wrong stack
Kz=rf"(\ w [O (\ c _ (case (case tag [#equalsData cre {KEY(CON)}] [#lessThanInteger {DL} [#unIData c]]) (\ e _ [#chooseList e]) (\ _ f f))) w])"
F['skip-type']=prog(EXT,rf"(case {U('[(case '+MAP+' (\\ _ [(case (case tag fs unit) '+Kz+') ext])) fs]')} error unit)")
# seed 5: the output's fields tested one level down
def fields(C): return rf"[W [O (\ a r (case [#equalsData a w] false [#equalsData [#constrData kt r] [#constrData tag [#mkCons {V} {C}]]]))] {OUTS}]"
F['fields']=prog(LOW,tail(rf"[O (\ w [O (\ c _ (case (case tag [#equalsData cre (case [#unConstrData c] (\ kt {fields(CON)}))] {less('c')}) #chooseList)) w]) (case tag red low)]"))
# seed 4: a walker for records (inputs and outputs), the signers by a loop of their own
Wr=r"(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [O test h] (case t [s s]) #headList))]))"
Vr=r"[O (\ _ #headList) [W (\ r res (case [#equalsData r own] false (constr 1 res))) ins]]"
SIG=r"[#unMapData (case u (\ sg [(case [#unListData sg] [(\ p [p p]) (\ s h t (case [#equalsData cre h] (case t [s s]) #headList))])]))]"
def rec():
    p=F['fields'].replace(MAP,SIG).replace(V,Vr).replace("[W [O (\\ a r","[W (\\ a r").replace("closed","closed")
    p=p.replace(f"))] {OUTS}]",f")) {OUTS}]").replace(f"(let (W {W} O {O})",f"(let (O {O} W {Wr})")
    return p
F['rec']=rec()
# c is used once in pick2 and s8, so the last-but-one record can be opened by hand: same bits, fewer steps
C1=r"(case [#unConstrData w] (\ _ #headList))"
F['pick3']=prog(RG,tail(rf"[O (\ w (case [(case tag [#equalsData cre] (\ v {less('v')})) (case [#unConstrData {C1}] (\ kt (case tag {pay('kt',CON)} #headList)))] #chooseList)) (case tag red rg)]"))
F['s8h']=prog(RG,tail(rf"[O (\ w (case (case [#unConstrData {C1}] (\ kt cs (case tag [#equalsData cre [{pay('kt',CON)} cs]] {less('[#headList cs]')}))) #chooseList)) (case tag red rg)]"))
F['eq-s8h']=prog(RG,tail(rf"[O (\ w (case [#equalsData cre (case [#unConstrData {C1}] (\ kt (case tag {pay('kt',CON)} (\ cs (case {less('[#headList cs]')} w)))))] #chooseList)) (case tag red rg)]"))
# the range stays closed until the refund asks for its lower bound; the shared descent is best-10289's
CT=r"(case tag red (case [#unConstrData rg] (\ _ #headList)))"
def m1r(eq): return prog(RG,tail(rf"[O (\ w [O (\ c _ (case (case tag {eq} {less('c')}) #chooseList)) w]) {CT}]"))
F['m1r']=m1r(f"[#equalsData cre {KEY(CON)}]")
F['m1r-swap']=m1r(f"[#equalsData {KEY(CON)} cre]")
if __name__=='__main__':
    for n,s in F.items():
        s+=')'*(s.count('(')-s.count(')')); (D/f'{n}.src').write_text(s+'\n')
