from mk import *
RFb=r'(\ _ [open (\ s _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] tag)) bnd])'
A=dict(AWB=r'(\ w extra ',END='#tailList',MAP=False,BNDW=False,RF=RFb)
S='[#constrData %s %s]'
DK='[SRCH (case CRED #dropList)]'
V={
'a3-drop':prog(C1='tag',SLOT=S%('tag','extra'),KEY=DK,**A),
'a3b-drop':prog(C1='tag',SLOT=S%('tag','extra'),KEY='[#headList (case [#unConstrData (case [#unConstrData w] (\ _ SRCH))] #dropList)]',**A),
'UNSAFE-a4-ktslot':prog(C1='tag',SLOT=S%('kt','extra'),**A),
'UNSAFE-a4-ktslot-miss':prog(C1='tag',SLOT=S%('kt','extra'),MISS='kt',**A),
'UNSAFE-a1-miss':prog(SLOT=S%('tag','extra'),MISS='tag',**A),
'a5-casekt':prog(C1='(case kt tag)',SLOT=S%('kt','extra'),**A),
'a2-swap':prog(C1='tag',SLOT=S%('kt','u')),
}
for k,v in V.items(): open(k+'.src','w').write(v+'\n')
n=open('../r3-orch/UNSAFE-10937-notag.src').read()
m=n.replace('[#constrData kt22','[#constrData fields18')
open('UNSAFE-10937-notag-kt.src','w').write(m)                       # tag proved, kt not
open('UNSAFE-10937-miss-kt.src','w').write(m.replace('own8 r24] false','own8 r24] kt22'))
