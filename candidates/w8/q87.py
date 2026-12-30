"""Q87 variants from one template of base-11038. The first thing it does is check the template rebuilds the base."""
import pathlib,re
B=open("candidates/x0/base-11038.src").read()
D=pathlib.Path("candidates/w8"); norm=lambda s:re.sub(r"\s+","",s)
L0="(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))"
L1="(\\ test [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])"   # takes head and tail
def S0(t,l): return f"[search {t} {l}]"
def S1(t,l): return f"(case [#unListData {l}] [search {t}])"
def K(S):
    inp=S("[open (\\ r res (case [#equalsData r own] false (constr 1 res)))]","ins")
    pay=f"[#constrData kt [#mkCons w [#mkCons [open (\\ _ #headList) {inp}] [#unListData (data 82d87980d87a80)]]]]"
    return f"(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt {S(f'[#equalsData {pay}]','(case txr (\\ _ #headList))')}))"
START="[open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] fields))]]]"
BASEBODY=lambda sig,award,dl="":f"(case [#dropList 6 txr] (\\ range g (case [(case [#unMapData {sig}] (\\ _ (case [#unConstrData red] (\\ tag fields (case tag {award} (\\ _ {START})))))) range] error unit)))"
def prog(L,body):
    return f"(let (search {L} open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) [open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ {body})]]))]))))]])"
SIG="(case g [search [#equalsData poster]])"
AW=lambda eq:f"(case fields (\\ w (case {eq} #chooseList)))"
assert norm(prog(L0,BASEBODY(SIG,AW(f"[#equalsData {K(S0)} poster]"))))==norm(B)
out={}
out["q87-a-shared-test"]=prog(L0,f"[(\\ t {BASEBODY('(case g [search t])',AW(f'[t {K(S0)}]'))}) [#equalsData poster]]")
out["q87-b-bytes"]=prog(L0,BASEBODY(SIG,AW(f"[#equalsByteString [#unBData {K(S0)}] [#unBData poster]]")))
# award and refund apart: the award's list starts with the winner's key
def split(aw,ref): return f"(case [#dropList 6 txr] (\\ range g (case [(case [#unConstrData red] (\\ tag fields (case tag {aw} {ref}))) range] error unit)))"
def award(m): return f"(case fields (\\ w more2 [#chooseList more2 [#tailList [#unMapData {m}]]]))"
# floors: refund loses its signature check, and a hit on the winner's key is NOT refused
out["UNSAFE-q87-c-floor-mkcons"]=prog(L0,split(award(f"(case g (\\ sg [search [#equalsData poster] [#listData [#mkCons {K(S0)} [#unListData sg]]]]))"),START))
out["UNSAFE-q87-d-floor-direct"]=prog(L1,split(award(f"(case g (\\ sg [search [#equalsData poster] {K(S1)} [#unListData sg]]))"),START))
# exact: place of the hit told by one more waiting argument, which only a miss on the key puts there
pos=f"(case g (\\ sg g2 [search [#equalsData poster] {K(S1)} (case [#unListData sg] (\\ a b (constr 0 a b g2)))]))"
refsig=f"[(\\ _ {START}) (case g (\\ sg (case [#unListData sg] [search [#equalsData poster]])))]"
out["UNSAFE-q87-e-place-norefundsig"]=prog(L1,split(award(pos),START))
out["q87-e-place"]=prog(L1,split(award(pos),refsig))
for n,s in out.items(): (D/f"{n}.src").write_text(s+"\n")
