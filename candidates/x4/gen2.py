"""Whole programs, one per evaluation order. ID = hit result."""
import subprocess, sys
from gen1 import OPEN, SEARCH
D='[#unListData (data 82d87980d87a80)]'
def let(b,first=True,extra=''):
    return f"(let (open {OPEN} {'first [open (\\ a _ a)]' if first else ''} search {SEARCH} {extra}) {b})"
PURP=lambda B:"(case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ "+B+")]]))])"
KEY='(case [#unConstrData [first w]] (\\ kt (case kt #headList)))'
PAY='[#constrData tag [#mkCons w [#mkCons [#headList money] '+D+']]]'
S='[search [#equalsData poster]]'
LE='[#lessThanEqualsInteger [#unIData %s] [#unIData [#headList dl]]]'
OUTS='(case txr (\\ _ #headList))'
V={}
# F1: every award list is eaten where it arrives: inputs -> (hit eats txr) -> outputs -> (hit eats t2) -> signers -> (hit eats) -> redeemers
CH='[open [search [open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _ (constr 1 (\\ txr (case [#tailList txr] [search '+PAY+'2]))))])))]] tx]'
CH=CH.replace('[search '+PAY+'2]','[search [#equalsData '+PAY+']]')
AW1='(\\ w (case [#equalsData '+KEY+' poster] (case (case [#dropList 5 '+CH+'] S) (\\ rd _ (case [#unMapData rd] (\\ _ m (case m error (\\ x x))))))))'
RF1='[open (\\ _ txr (case [#dropList 6 txr] [open [open [open (\\ t _ _ _ g (case '+LE%'t'+' (case (case g S) (\\ _ _ tag))))]]])) tx]'
V['F1']=let('[open (\\ tx cr (case cr (\\ red more '+PURP('[(\\ S (case (case [#unConstrData red] (\\ tag fields (case fields '+AW1+' '+RF1+'))) error unit)) '+S+']')+')))]')
# F2: one chain for both answers; the lock's input is found in a refund too; the map test at the end is conditional on the tag
OS='(case [#unConstrData red] (\\ tag fields (case fields (\\ w e (case e error (case [#equalsData '+KEY+' poster] [search [#equalsData '+PAY+']]))) (\\ _ t2 (case '+LE%'[first [first [first [#headList [#dropList 4 t2]]]]]'+' (case tag error t2))))))'
CH2='[open [search [open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _ (constr 1 (\\ txr (case [#tailList txr] '+OS+'))))])))]] tx]'
V['F2']=let('[open (\\ tx cr (case cr (\\ red more '+PURP('(case (case [#dropList 5 '+CH2+'] '+S+') (\\ rd _ (case [#unMapData rd] (\\ _ m (case m (\\ _ _ (case [#unConstrData red] (\\ tag _ (case tag error unit)))) unit)))))')+')))]')
# F3: signers searched straight off the drop, the range fetched again by a refund
CHK='(case [#unMapData rd] (\\ _ [search [#equalsData '+PAY+'] '+OUTS+']))'
T='[open (\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _ '+CHK+')])))]'
AW='(\\ w (case [#equalsData '+KEY+' poster] [search '+T+' ins]))'
def disp(a,r): return '(case [#unConstrData red] (\\ tag fields (case fields '+a+' '+r+')))'
TOP=lambda B:'[open [open (\\ ins txr cr (case cr (\\ red more '+PURP(B)+')))]]'
RF3='(case '+LE%'[first [first [first [#headList [#dropList 6 txr]]]]]'+' tag)'
V['F3']=let(TOP('(case (case (case [#dropList 7 txr] '+S+') (\\ rd _ '+disp(AW,RF3)+')) error unit)'))
# F4: no first: the range and the winner are opened with the continuation waiting
AW4='(\\ w [open (\\ cred _ (case [#equalsData (case [#unConstrData cred] (\\ kt (case kt #headList))) poster] [search '+T+' ins])) w])'
RF4='[open [open [open (\\ t _ _ _ (case '+LE%'t'+' tag))]] range]'
SG=lambda a,r:'(case (case [#dropList 6 txr] (\\ range g (case (case g '+S+') (\\ rd _ '+disp(a,r)+')))) error unit)'
V['F4']=let(TOP(SG(AW4,RF4)),first=False)
# F5: the answer is chosen first and its branch eats range and signers as they arrive
AW5='(\\ w e _ g (case [SS g] (\\ rd _ (case [#equalsData '+KEY+' poster] [search '+T+' ins e]))))'
RF5='[open [open [open (\\ t _ _ _ g (case [SS g] (\\ _ _ (case '+LE%'t'+' tag))))]]]'
V['F5']=let(TOP('[(\\ SS (case (case [#dropList 6 txr] '+disp(AW5,RF5)+') error unit)) (\\ g (case g '+S+'))]'))
# F6: leftover-of-two: hit = K, so the test's tail and the redeemers' tail are both eaten by one hit
if __name__=='__main__':
    fs=[]
    for n,p in V.items(): open(f'UNSAFE-{n}.src','w').write(p); fs.append(f'candidates/x4/UNSAFE-{n}.src')
    print(subprocess.run(['.venv/bin/python','lab/r2/price.py','round2',*fs],cwd='../..',capture_output=True,text=True).stdout)
