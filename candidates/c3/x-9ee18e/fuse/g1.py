H='(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r %s)))'
S='[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]'
K='[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]'
Ko='[#unListData (case [#unConstrData o] (\\ _ #headList))]'
OPT='(case (case [#unConstrData (case r (\\ _ #headList))] #dropList) (\\ o _ %s))'
T='[#equalsData x y]'
U='(\\ _ unit)'
def w(n,b): open(n+'.src','w').write(H%b+'\n')
def fam(n,wrap,K):
  w('ee'+n, wrap%f'[(\\ e [{U} [e e [e e {S}]]]) (\\ e m (case m (\\ y [(\\ q (case {K} [q q])) (\\ s x n (case {T} (case n [s s] [e e]) (\\ m m)))])))]')
  w('tt'+n, wrap%f'[(\\ t [{U} (case (case {S} [t t]) [t t])]) (\\ t y m [(\\ q (case {K} [q q])) (\\ s x n (case {T} (case n [s s] (case m [t t])) m))])]')
  w('tl'+n, wrap%f'[(\\ t [{U} [(case [(case {S} t) t] t) t]]) (\\ y m t [(\\ q (case {K} [q q])) (\\ s x n (case {T} (case n [s s] [(case m t) t]) m))])]')
fam('0','%s',K)
fam('o',OPT,Ko)
fam('L','[(\\ L %s) '+K+']','L')
