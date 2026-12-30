from mk import *
def u(names,b): return app('U',lam(names,b))           # function of a Data
def uf(names,b): return u('_ f',case('f',lam(names,b)))
inner=case(eq('c',app('#headList','hs')),'#tailList')
out=app('M',lam('s h t',case(eq('h',exp('tag','w',app('#headList',app('#tailList','x')))),case('t','[s s]'),inner)),app('#headList',app('#dropList','2','T')))
ins=app('M',lam('s i t',app('U',lam('_ f',case('f',lam('r o',case(eq('own','r'),case('t','[s s]'),case('o',u('_ x _',out)))))),'i')),app('#headList','T'))
A=lam('w lo',case('lo','error',app('U',lam('_ af',case('af',u('ct hs _',case('ct',ins)))),'w')))
start=case(app('#dropList','7','T'),u('_ a _',case('a',u('_ b _',case('b',u('_ e _',app('#unIData',app('#headList','e'))))))))
R=case(app('#lessThanEqualsInteger',start,app('#unIData',app('#headList','dl'))),lam('_','tag'))
sig=case(app('#dropList','8','T'),app('M',lam('s h t',case(eq('c','h'),case('t','[s s]'),'#headList'))))
Z=case(app(case('fs',A,R),app('#unMapData',sig)),'error','unit')
p=u('_ cf',case('cf',u('_ T r1',case('r1',u('tag fs r2',case('r2',u('_ pf _',case('pf',lam('own r3',case('r3',u('_ sf _',case('sf',u('_ df _',case('df',lam('c dl',Z)))))))))))))))
save('k1.src','''; K: no search helper and no field helper. U opens a Constr and feeds (tag, fields); M only starts a loop.
; The three loops are written out and nested, so a hit simply goes on with the rest of the award.''',
let([('U',lam('g d',case('[#unConstrData d]','g'))),('M',lam('w d',case('[#unListData d]','[w w]')))],p))
