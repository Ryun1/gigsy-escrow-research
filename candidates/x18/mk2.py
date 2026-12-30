exec(open('mk.py').read().split("V={}")[0]); V={}
def T(sel,t,flip=0):
    aw='[#equalsData cre ['+pay(t)+' ks]]' if flip else '[#equalsData ['+pay(t)+' ks] cre]'
    return '(\\ y _ (case [#unConstrData y] (\\ ct ks (case (case '+sel+' '+aw+' '+LE%'[#headList ks]'+') #chooseList))))'
def body(k): return '(case [#dropList 6 tx] (\\ range u (case (case [#unConstrData red] (\\ tag (case [#unMapData '+SIG+'] (\\ _ [O (\\ w [O '+k+' w]) (case tag red range)])))) error unit)))'
V['c1']=body(T('tag','ct')); V['c2']=body(T('ct','tag')); V['c3']=body(T('tag','ct',1))
for n,b in V.items(): open(n+'.src','w').write(HEAD.replace('BODY',b)+'\n')
print(*[n+'.src' for n in V])
