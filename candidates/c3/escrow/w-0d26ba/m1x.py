"""m1x.py: m1's shared descent (best-10289) on the other skeletons. Text changes to best-10289.src, each one checked to apply."""
from pathlib import Path
s=Path('../best-10289.src').read_text().strip()
def ch(t,*rs):
    for a,b in rs: assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
    return t
LE='[#lessThanEqualsInteger [#unIData c] [#unIData [#headList dl]]]'
out={}
# the tag before the purpose and datum: the fields have to wait under a name
out['m1-early']=ch(s,('(case cr (\\ red more (case more ','(case cr (\\ red (case [#unConstrData red] (\\ tag fs more (case more '),('(case (case [#unConstrData red] (\\ tag (case [#unMapData','(case [(case [#unMapData'),('(case tag red low)])))) error unit)','(case tag red low)])) fs] error unit)'),(')]))]]))]))))]])',')]))]]))]))))))]])'))
# only the refund opens the range
out['m1-range']=ch(s,('[O (\\ low _ u ','(\\ range u '),('error unit))]))]]))]','error unit))))]]))]'),('(case tag red low)','(case tag red range)'),(LE,'[O (\\ s _ '+LE.replace('c]','s]',1)+') c]'))
# the outputs before the signer: the map is worked out as the argument, after the payment
out['m1-late-map']=ch(s,('(case [#unMapData (case u [W [#equalsData cre]])] (\\ _ [O','[(\\ m [O'),('(case tag red low)]))','(case tag red low)]) M]')) if 0 else None
t=ch(s,('(case [#unMapData (case u [W [#equalsData cre]])] (\\ _ [O (\\ w ','[[O (\\ w '),(') w]) (case tag red low)]))',') w]) (case tag red low)] [#tailList [#unMapData (case u [W [#equalsData cre]])]]]'))
out['m1-late-map']=t
for n,x in out.items(): Path(n+'.src').write_text(x+'\n'); print(n,x.count('(')-x.count(')'),x.count('[')-x.count(']'))
