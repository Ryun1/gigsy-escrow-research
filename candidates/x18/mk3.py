exec(open('mk.py').read().split("V={}")[0]); V={}
def body(k): return '(case [#dropList 6 tx] (\\ range u (case (case [#unConstrData red] (\\ tag (case [#unMapData '+SIG+'] (\\ _ [O (\\ w [O [O '+k+'] w]) (case tag red range)])))) error unit)))'
# the credential's tag is not proved: a script winner gets through
def K(p,t): return '(\\ x _ _ (case (case tag '+p+' '+LE%'x'+') #chooseList))'
V['UNSAFE-d1']=body(K('[(\\ _ [#equalsData x cre]) '+pay('tag')+']','tag'))
V['UNSAFE-d2']=body(K('(case '+pay('tag')+' [#equalsData x cre])','tag'))
for n,b in V.items(): open(n+'.src','w').write(HEAD.replace('BODY',b)+'\n')
print(*[n+'.src' for n in V])
