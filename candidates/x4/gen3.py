"""Orders built on the 11,153 shape: hit = headList, value found first."""
import subprocess, sys
OPEN='(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))'
HIT='#headList'
def search(hit=HIT): return '(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) '+hit+'))]))'
D='[#unListData (data 82d87980d87a80)]'
def let(b,first='[open (\\ a _ a)]',extra='',hit=HIT):
    return f"(let (open {OPEN} {'first '+first if first else ''} search {search(hit)} {extra}) {b})"
VAL='[open (\\ _ #headList) [search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]'
def PAY(tag,v=VAL): return '[#constrData '+tag+' [#mkCons w [#mkCons '+v+' '+D+']]]'
OUTS='(case txr (\\ _ #headList))'
S='[search [#equalsData poster]]'
LE='[#lessThanEqualsInteger [#unIData %s] [#unIData [#headList dl]]]'
F3='[first [first [first range]]]'
CRED='[#unConstrData [first w]]'
def P(body): return ('[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ '+body+')]]))]))))]]')
def G(inner,l='_ rest'): return '(case [#dropList 6 txr] (\\ range g (case [#unMapData (case g '+S+')] (\\ '+l+' '+inner+'))))'
V={}
KEY1='[search [#equalsData '+PAY('tag')+'] '+OUTS+' (case '+CRED+' #dropList)]'
V['H0']=let(P(G('(case (case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w extra (case [#equalsData poster (case '+CRED+' (\\ kt [search [#equalsData '+PAY('kt')+'] '+OUTS+']))] (case rest error extra)))) (case '+LE%F3+' fields)))) error unit)')))
V['H1']=let(P(G('(case (case [#unConstrData red] (\\ tag fields (case fields (\\ w extra (case [#equalsData poster '+KEY1+'] (case rest error extra))) (case '+LE%F3+' tag)))) error unit)')))
# H2: rest and extra both wait on the spine
V['H2']='';V.pop('H2')
V['H2']=let(P('(case '+G('(case [#unConstrData red] (\\ tag fields (case fields (\\ w extra (case [#equalsData poster '+KEY1+'] (case extra error #nullList))) (case '+LE%F3+' (\\ _ tag)))))','_')+' error unit)'))
if __name__=='__main__':
    fs=[]
    for n,p in V.items(): open(f'UNSAFE-{n}.src','w').write(p); fs.append(f'candidates/x4/UNSAFE-{n}.src')
    print(subprocess.run(['.venv/bin/python','lab/r2/price.py','round2',*fs],cwd='../..',capture_output=True,text=True).stdout)
    print(subprocess.run(['.venv/bin/python','candidates/x4/score.py',*fs],cwd='../..',capture_output=True,text=True).stdout)
