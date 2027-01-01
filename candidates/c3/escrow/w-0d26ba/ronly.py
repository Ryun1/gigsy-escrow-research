"""ronly.py: only the refund opens the range; the award takes its empty list from the datum instead. Hand-picked spellings, no search."""
from pathlib import Path
from early import S,O,H,VAL,OUT,D,SIG,LE,first
def pay(k,W,nd,e): return f'[search [#equalsData [#constrData {k} [#mkCons {W} [#mkCons {VAL} [#mkCons {nd} {e}]]]]] {OUT}]'
def frame(info,body,datum='nil'):
    k=f'(case opt [open [open (\\ poster dl {datum} _ (case [#dropList 6 txr] (\\ range g {body})))]])'
    pre,post=('(case cr (\\ red more (case more ',')))') if info=='late' else ('(case cr (\\ red (case [#unConstrData red] (\\ tag fields more (case more ',')))))')
    return f'(let (search {S} open {O})\n[open [open (\\ ins txr cr {pre}[open (\\ own opt _ {k})]{post})]])'
W='[#headList fields]'
Ac=f'[open (\\ c _ (case [#equalsData poster (case [#unConstrData c] (\\ kt {pay("kt",W,"[#constrData tag nil]","nil")}))] #chooseList))]'
R=f'(\\ _ [open [open [open (\\ s _ _ _ (case {LE("s")} tag))]]])'
M=lambda x,arg:f'(case [(case [#unMapData {SIG}] (\\ _ {x})) {arg}] error unit)'
SP=lambda a,r:f'(case [#unConstrData red] (\\ tag fields (case fields {a} {r})))'
out={}
NONE='[#mkCons [#constrData 1 nil] nil]'  # closed is [None], the output's empty script field; nil in its place refuses every award (UNSAFE-ronly*)
Ac=Ac.replace('[#constrData tag nil]] nil]','[#constrData tag nil]] '+NONE+']') if '[#constrData tag nil]] nil]' in Ac else Ac.replace('[#mkCons [#constrData tag nil] nil]','[#mkCons [#constrData tag nil] '+NONE+']')
out['ronly']=frame('late',M(SP(Ac,R),'range'))
out['ronly-early']=frame('early',M(f'(case fields {Ac} {R})','range'))
# redeemer first, winner named
from early import early, pay as paye
KT=lambda o:f'(case [#equalsData poster (case [#unConstrData {o}] (\\ kt {paye("kt","w","[#constrData tag nil]")}))] #chooseList)'
Rs=f'(\\ _ [open (\\ s _ (case {LE("s")} tag))])'
out['early-w']=early(M(f'(case fields (\\ w {KT(first("w"))}) {Rs})','bnd'))
out['early-w2']=early(M(f'(case fields (\\ w [open (\\ c _ {KT("c")}) w]) {Rs})','bnd'))
if __name__=='__main__':
    for n,s in out.items(): Path(n+'.src').write_text(s+'\n'); print(n,s.count('(')-s.count(')'),s.count('[')-s.count(']'))
