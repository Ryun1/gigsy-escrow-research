"""Cuts one check at a time out of escrow/best-10174.src and writes the cut programs with the piece that was taken out."""
import re
C='/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/'; s=' '.join(l.strip('\n') for l in open(C+'escrow/best-10174.src') if not l.startswith('#')); s=re.sub(r'\s+',' ',s).strip()
OWN='[O (\\ _ #headList) [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]'
cuts={ # name: [(old,new)..], piece
'sign':[('[W [#equalsData cre]]','(\\ _ #headList)')],
'poster':[('(case [#equalsData cre (case','[(\\ _ #tailList) (case'),('(case tx (\\ _ #headList))]))] #tailList))','(case tx (\\ _ #headList))]))])')],
'deadline':[('[#lessThanInteger [#unIData [#headList dl]]]','(\\ _ true)')],
'value':[(OWN,'w')],
'extra':[('[#constrData kt ex]','[#constrData kt nil]')],
'pay':None,
'tag':None}
def sub(o,n,t):
    assert t.count(o)==1,(t.count(o),o); return t.replace(o,n)
i=s.index('[W [#equalsData [#constrData kt'); d=0
for j in range(i,len(s)):
    d+=(s[j] in '[(')-(s[j] in '])')
    if d==0: break
cuts['pay']=[(s[i:j+1],'#headList')]
cuts['tag']=[('[(case tag #unMapData (\\ _ [#unIData (case [#unConstrData bnd] (\\ _ #headList))]))','[(case fs (\\ _ _ #unMapData) (\\ _ [#unIData (case [#unConstrData bnd] (\\ _ #headList))]))')]
for n,l in cuts.items():
    t=s
    for o,x in l: t=sub(o,x,t)
    open(C+f'x-c05188/e-cuts/UNSAFE-no-{n}.src','w').write(t+'\n')
