"""cross.py: loop form x binder for the inner list x nesting x comparison, all written to out/ (names: FORM-NEST-BINDER-TEST)"""
import os
os.makedirs('out',exist_ok=True)
INFO='(case r (\\ _ #headList))'
OPT=f'[#headList (case [#unConstrData {INFO}] #dropList)]'
DAT=lambda o:f'(case [#unConstrData {o}] (\\ _ #headList))'
SF='(case [#unConstrData tx] (\\ _ [#dropList 8]))'
K=f'[#unListData {DAT(OPT)}]'; S=f'[#unListData [#headList {SF}]]'
# binder: (wrapper round the program, text of the list where it's used)
BK={'0':('%s',K),
 'info':(f'[(\\ i %s) {INFO}]',f'[#unListData {DAT("[#headList (case [#unConstrData i] #dropList)]")}]'),
 'opt':(f'(case (case [#unConstrData {INFO}] #dropList) (\\ o _ %s))',f'[#unListData {DAT("o")}]'),
 'dat':(f'[(\\ d %s) {DAT(OPT)}]','[#unListData d]'),
 'list':(f'[(\\ L %s) {K}]','L')}
BS={'0':('%s',S),'cell':(f'(case {SF} (\\ z _ %s))','[#unListData z]'),'list':(f'[(\\ L %s) {S}]','L'),
 'flds':(f'[(\\ z %s) {SF}]','[#unListData [#headList z]]')}
U='(\\ _ unit)'; J='(\\ _ error)'
def body(T,O,N):
  q='(\\ q (case %s [q q]))'%N; ql='(\\ h [(case %s h) h])'%N
  P='(\\ q (case %s [q q]))'%N
  inner=lambda end,hit:f'[{q} (\\ s x n (case {T} (case n [s s] {end}) {hit}))]'
  B=lambda end,hit:f'(\\ s x n y (case {T} [(case n [s s] {end}) y] {hit}))'
  two=f'[{U} (case (case {O} w) w)]'
  F={}
  F['a']=f'[(\\ e [{U} [e e [e e {O}]]]) (\\ e m (case m (\\ y {inner("[e e]","(\\ m m)")})))]'
  F['t']=f'[(\\ t [{U} (case (case {O} [t t]) [t t])]) (\\ t y m {inner("(case m [t t])","m")})]'
  F['tw']=f'[(\\ w {two}) [(\\ t [t t]) (\\ t y m {inner("(case m [t t])","m")})]]'
  # the pun of n651: the end leaves the inner loop where the outer self should be; right only when at most one end may be reached
  F['pun']=f'[(\\ t [{U} [(case [(case {O} t) t] t) t]]) (\\ y m t [(\\ q [(case {N} q) q]) (\\ x n q (case {T} [(case n q (case m t)) q] m))])]'
  F['g']=f'[(\\ p [(\\ w {two}) [p {B("(\\ _ m (case m [p s]))","(\\ m m)")}]]) {P}]'
  F['e1']=f'[(\\ g [(\\ f [{U} [f [f {O}]]]) [g {B("(\\ _ [g s])","(\\ m m)")}]]) (\\ q m (case m (case {N} [q q])))]'
  E=f'(\\ h _ m (case m [(case {N} h) h]))'; b2=f'(\\ x n h y (case {T} [(case n h E) h y] (\\ m m)))'
  F['e2']=f'[(\\ E [(\\ f [{U} [f [f {O}]]]) [E {b2} {J}]]) {E}]'
  # a unit for the outer list makes the outer step give back the started walk: one digging, nothing named
  F['e2u']=f'[(\\ E [(\\ w {two}) [E {b2} {J} unit]]) {E}]'
  F['e1u']=f'[(\\ g [(\\ w {two}) [g {B("(\\ _ [g s])","(\\ m m)")} unit]]) (\\ q m (case m (case {N} [q q])))]'
  F['tok']=f'[(\\ w [{U} [(case [(case {O} w) w] w) w]]) [{P} {B("(\\ _ m k [(case m k) k])","(\\ m _ m)")}]]'
  F['one']=f'[(\\ p [(\\ w [{U} [(case {O} w) w]]) [p {B("(\\ _ m (case m [p s]))","(\\ m k (case m k))")}]]) {P}]'
  F['open']=f'[(\\ p [(\\ w [{U} [w [w {O}]]]) [p (\\ s x n l (case l (\\ y m (case {T} [(case n [s s] (\\ _ [p s m])) l] m))))]]) {P}]'
  F['in']=f'[(\\ f [{U} [f [f {O}]]]) [(\\ e [e e]) (\\ e [(\\ v m (case m (\\ y [(\\ q (case v [q q])) (\\ s x n (case {T} (case n [s s] [e e]) (\\ m m)))]))) {N}])]]'
  return F
TS={'d':'[#equalsData x y]','b':'[#equalsByteString [#unBData x] [#unBData y]]'}
for t,T in TS.items():
  for nest,(O,BB) in {'so':(S,BK),'ko':(K,BS)}.items():
    for b,(wr,N) in BB.items():
      for f,x in body(T,O,N).items():
        open(f'out/{f}-{nest}-{b}-{t}.src','w').write('(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r %s)))\n'%(wr%x))
