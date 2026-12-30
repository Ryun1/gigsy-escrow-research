"""W18: builds the hand-made forms with the ending (case Z unit). Run from the repo root."""
import os
D='candidates/w18/'
HEAD='(let (search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))])) open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) '
VAL='[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]'
MAP='[#unMapData (case g [search [#equalsData poster]])]'
CRED='[#unConstrData (case [#unConstrData w] (\\ _ #headList))]'
OUTS='(case txr (\\ _ #headList))'
LE='[#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]]'
CONST='[#unListData (data 82d87980d87a80)]'
def pay(con,tail): return f'[search [#equalsData [#constrData {con} [#mkCons w [#mkCons {VAL} {tail}]]]] {OUTS}]'
def slot(con,l): return f'[#mkCons [#constrData {con} {l}] closed]'
def eq(p,drop=False):
    k = f'[{p} (case {CRED} #dropList)]' if drop else f'(case {CRED} (\\ kt {p}))'
    return f'[#equalsData {k} poster]'
def early(body,ending='unit'):   # range opened early: bnd, closed
    return HEAD+f'[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] [open [open (\\ bnd closed _ g (case {body} {ending}))]]))]]))]))))]]'+')'
def late(body,ending='unit'):    # range waits, constant [NoDatum, None]
    return HEAD+f'[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] (\\ range g (case {body} {ending}))))]]))]))))]]'+')'
def split(A,R): return f'(case {MAP} (\\ _ rest (case [#unConstrData red] (\\ tag fields (case fields {A} {R})))))'
def bytag(A,R): return f'(case {MAP} (\\ _ rest (case [#unConstrData red] (\\ tag fields (case tag (case fields {A}) {R})))))'
RE=lambda e:f'[open (\\ s _ {e}) bnd]'
RL=lambda e:f'[[open [open [open (\\ s _ _ _ {e})]]] range]'
A=lambda e:f'(\\ w extra (case rest error {e}))'
AX=lambda e:f'(\\ w extra (case rest error (case extra error {e})))'
T1=f'(case tag error {LE})'; F0=f'(case fields error {LE})'
F={
 # early range
 'UNSAFE-n1-ktslot': early(split(A(eq(pay('tag',slot('kt','extra')))),RE(T1))),          # a4's hole
 'UNSAFE-n1-tagslot': early(split(A(eq(pay('kt',slot('tag','extra')))),RE(T1))),         # a1's hole
 'n2-rettag': early(split(A('(case '+eq(pay('kt',slot('tag','extra')))+' tag)'),RE(T1))),
 'n3-drop': early(split(A(eq(pay('tag',slot('tag','extra')),True)),RE(T1))),
 'n4-casekt': early(split(A(eq(pay('(case kt tag)',slot('kt','extra')))),RE(T1))),
 'n0-e1-nil': early(split(AX(eq(pay('kt',slot('tag','extra')))),RE(T1))),
 'UNSAFE-n5-bytag-junk': early(bytag(A(eq(pay('kt',slot('tag','extra')))),RE(LE))),      # refund with junk fields
 'n6-bytag': early(bytag(A(eq(pay('kt',slot('tag','extra')))),RE(F0))),
 # late range, constant
 'k1-c10': late(split(AX(eq(pay('tag',CONST),True)),RL(T1))),
 'k2-bothtags': late(split(AX(eq(pay('(case kt tag)',CONST))),RL(T1))),
 'k3-11038': late(bytag(AX(eq(pay('kt',CONST))),RL(F0))),
 'UNSAFE-k4-notag': late(split(AX(eq(pay('kt',CONST))),RL(T1))),
}
for n,s in F.items(): open(D+n+'.src','w').write(s+'\n')
# neighbours: old ending (case Z error unit) with the refund returning lessThan, and a shared last test by tag
LT='[#lessThanInteger [#unIData [#headList dl]] [#unIData s]]'
def aform(body): return HEAD+f'[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ (case [#dropList 6 txr] [open [open (\\ bnd closed _ g (case [(case [#unConstrData red] (\\ tag fields {body})) {MAP}] error unit))]]))]]))]))))]]'+')'
P=f'(case {eq(pay("kt",slot("tag","extra")))} #tailList)'
G={
 'UNSAFE-p1-old-bytag-lt': aform(f'(case tag (case fields (\\ w extra {P})) (\\ _ {RE(LT)}))'),
 'p2-old-bytag-fields': aform(f'(case tag (case fields (\\ w extra {P})) (\\ _ {RE("(case "+LE+" fields)")}))'),
 'p3-old-tagfirst-lt': aform(f'(case fields (\\ w extra (case {eq(pay("kt",slot("tag","extra")))} (case tag #tailList))) (\\ _ {RE("(case tag error "+LT+")")}))'),
 't1-shared-cmp': early(f'(case {MAP} (\\ _ rest (case [#unConstrData red] (\\ tag fields (case (case tag (case fields (\\ w extra {eq(pay("kt",slot("tag","extra")))})) {RE(LE)}) (case tag rest fields))))))','error unit'),
}
for n,s in G.items(): open(D+n+'.src','w').write(s+'\n')
