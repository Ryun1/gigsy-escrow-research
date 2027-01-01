import sys; sys.path[:0]=['lab/r2','lab','lab/c3']; import uplc,cases,subprocess
M='candidates/c3/x-f4d10f/arch/micro/'
PRE='[(\\ O [O [O (\\ i t c (case [#tailList c] [O [O [O (\\ m p [(\\ s [(case [#unListData (case t (\\ _ #headList))] s) s]) [O (\\ a f r z '
POST=')]])]]]))]]) (\\ k x (case (case [#unConstrData x] #dropList) k))]'
PICK='(case p (case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList)))'
AM=f'[#unIData {PICK}]'
E='[(case r z) z]'; U='(\\ _ _ _ unit)'
V={}
def lk(v): return f'[#lookupCoin $ $ [#unValueData {v}]]'
EQ='[#equalsData a m]'
V['base785']=f'(case (case {EQ} false [#lessThanEqualsInteger {AM} {lk("[#headList f]")}]) {E} {U})'
V['in']=f'(case (case {EQ} false [#lessThanEqualsInteger {AM} {lk("(case f (\\ v _ v))")}]) {E} {U})'
V['unv']=f'(case (case {EQ} false [#lessThanEqualsInteger {AM} [#lookupCoin $ $ (case f (\\ v _ [#unValueData v]))]]) {E} {U})'
V['lookup']=f'(case (case {EQ} false [#lessThanEqualsInteger {AM} (case f (\\ v _ {lk("v")}))]) {E} {U})'
V['le']=f'(case (case {EQ} false (case f (\\ v _ [#lessThanEqualsInteger {AM} {lk("v")}]))) {E} {U})'
V['eq']=f'(case (case f (\\ v _ (case {EQ} false [#lessThanEqualsInteger {AM} {lk("v")}]))) {E} {U})'
V['all']=f'(case f (\\ v _ (case (case {EQ} false [#lessThanEqualsInteger {AM} {lk("v")}]) {E} {U})))'
# the other side of <=, the amount after the strings
V['lt']=f'(case (case {EQ} false (case f (\\ v _ [#lessThanEqualsInteger {AM} {lk("v")}]))) {E} {U})'
V['constr']=f'(case (case {EQ} false [#lessThanEqualsInteger {AM} (case (constr 0 $ $ [#unValueData [#headList f]]) #lookupCoin)]) {E} {U})'
V['constr-v']=f'(case (case {EQ} false [#lessThanEqualsInteger {AM} (case f (\\ v _ (case (constr 0 $ $ [#unValueData v]) #lookupCoin)))]) {E} {U})'
V['constr-v2']=f'(case (case {EQ} false (case f (\\ v _ [#lessThanEqualsInteger {AM} (case (constr 0 $ $ [#unValueData v]) #lookupCoin)]))) {E} {U})'
V['constr-in']=f'(case (case {EQ} false [#lessThanEqualsInteger {AM} (case (constr 0 $ $ (case f (\\ v _ [#unValueData v]))) #lookupCoin)]) {E} {U})'
# lams in front instead of the hit
PRE2=PRE.replace('(\\ m p [','(\\ m p _ _ _ [')

def ends(t,a=24,o=None):
    k=t[0]
    if k=='var': return a+12
    if k in('lam','force','delay'): return ends(t[1],a+4,o)
    if k=='app': return ends(t[2],ends(t[1],a+4,o),o)
    if k=='builtin': return a+11
    if k=='error': return a+4
    if k in('case','constr'):
        a=ends(t[1],a+4,o) if k=='case' else a+12
        for b in t[2]: a=ends(b,a+1,o)
        return a+1
    y=t[1]
    if y=='bytes': p=8-(a+10)%8; o.append((a,p-1)); return a+10+p+8
    return a+{'int':18,'unit':10,'bool':11}[y]
import itertools
rows=[]
for n,b in V.items():
    for k in range(4):
        q=b.replace(U,'unit' if k==3 else '(\\ '+'_ '*(3-k)+'unit)'); src=PRE.replace('(\\ m p [','(\\ m p '+'_ '*k+'[')+q+POST
        o=[]; e=ends(uplc.parse(src),24,o); rows.append((e,n,k,o)); open(f'{M}hand/shop-{n}-{k}.src','w').write(src+'\n')
for r in sorted(rows): print(r)
