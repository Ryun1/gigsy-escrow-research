import subprocess, sys
OPEN='(\\ k x (case (case [#unConstrData x] (\\ _ fs fs)) k))'
SEARCH='(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) (\\ x x)))]))'
KEY='(case [#unConstrData [first w]] (\\ kt (case kt #headList)))'
PAY='[#constrData tag [#mkCons w [#mkCons [#headList money] [#unListData (data 82d87980d87a80)]]]]'
def body(KEY=KEY,REF='(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] tag)',
  INS='(\\ r res (case [#equalsData r own] false (case res [open (\\ _ money _ CHK)])))',
  CHK='(case [#unMapData rd] (\\ _ [search [#equalsData PAY] (case txr (\\ _ #headList))]))'):
    return ('[open [open (\\ ins txr cr (case cr (\\ red more (case more [open (\\ own opt _ (case opt [open [open (\\ poster dl _ _ '
     '(case (case [#dropList 6 txr] (\\ range g (case (case g [search [#equalsData poster]]) (\\ rd _ (case [#unConstrData red] (\\ tag fields '
     '(case fields (\\ w _ (case [#equalsData '+KEY+' poster] [search [open '+INS.replace('CHK',CHK.replace('PAY',PAY))+'] ins])) '+REF+'))))))) error unit)'
     ')]]))]))))]]').replace('(\\ w _ ','(\\ w ')
def prog(b,o=OPEN,s=SEARCH,f='[open (\\ a _ a)]',pre=''):
    defs=['open',o]+(['first',f] if f else [])+['search',s]
    return f'(let ({pre} {" ".join(defs)}) {b})'
V={'base':prog(body()),
 'snd':prog(body(),o='(\\ k x (case [#sndPair [#unConstrData x]] k))'),
 'drop':prog(body(KEY='[#headList (case [#unConstrData [first w]] #dropList)]')),
 'U':prog(body(KEY='[U #headList [first w]]' and KEY),pre='U (\\ k l (case l k))',o='(\\ k x (case [#unConstrData x] (\\ _ [U k])))'),
 'inlfirst':prog(body(REF='[open [open [open (\\ t _ _ _ (case [#lessThanEqualsInteger [#unIData t] [#unIData [#headList dl]]] tag))]] range]',
     KEY='(case [#unConstrData [open (\\ a _ a) w]] (\\ kt (case kt #headList)))'),f=''),
}
if __name__=='__main__':
    fs=[]
    for n,p in V.items(): open(f'UNSAFE-m-{n}.src','w').write(p); fs.append(f'candidates/x4/UNSAFE-m-{n}.src')
    print(subprocess.run(['.venv/bin/python','lab/r2/price.py','round2',*fs],cwd='../..',capture_output=True,text=True).stdout)
