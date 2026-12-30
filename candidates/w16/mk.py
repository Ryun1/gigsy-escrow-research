SE=r'(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))'
OP=r'(\ k x (case [#unConstrData x] (\ _ fs (case fs k))))'
def prog(C1='kt',SLOT='[#constrData tag u]',CL='closed',AWB=r'(\ w ',END='#chooseList',RF=r'(\ _ [open (\ s _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] tag))])',MAP=True,BNDW=True,KEY=None,MISS='false',RB=None):
    srch=r'[search [#equalsData [#constrData %s [#mkCons w [#mkCons [open (\ _ #headList) [search [open (\ r res (case [#equalsData r own] %s (constr 1 res)))] ins]] [#mkCons %s %s]]]]] (case txr (\ _ #headList))]'%(C1,MISS,SLOT,CL)
    cred=r'[#unConstrData (case [#unConstrData w] (\ _ #headList))]'
    key=r'(case %s (\ kt %s))'%(cred,srch) if KEY is None else KEY.replace('SRCH',srch).replace('CRED',cred)
    aw=AWB+'(case [#equalsData %s poster] %s))'%(key,END)
    br=r'(case [#unConstrData red] (\ tag fields (case fields %s %s)))'%(aw,RF)
    m='[#unMapData (case g [search [#equalsData poster]])]'
    x=r'(case %s (\ _ %s))'%(m,br) if MAP else '[%s %s]'%(br,m)
    if BNDW: x='[%s bnd]'%x
    return r'(let (search %s open %s) [open [open (\ ins txr cr (case cr (\ red more (case more [open (\ own opt u (case opt [open [open (\ poster dl _ _ (case [#dropList 6 txr] [open [open (\ bnd closed _ g (case %s error unit))]]))]]))]))))]])'%(SE,OP,x)
if __name__=='__main__':
    V={'a2':prog()}
    for k,v in V.items(): open(k+'.src','w').write(v+'\n')
