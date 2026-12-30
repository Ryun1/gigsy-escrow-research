# a7's skeleton with other helper sets, for whole-contract comparison
from mk import *
def build(name,comment,F,FF,FFF,defs,rd=None,cr=None,inp=None,pur=None):
    def L(p,d=None,*r): return app('L',p,*([d] if d else []),*r)
    B=lambda: app(lam('_','lo'),case('[#tailList t1]',L(app('#equalsData',exp('ct','w','[#headList r2]')))))
    p=inp(B()) if inp else F(lam('r o',case(eq('own','r'),'false',case('o',F(lam('_ r2 _',B()))))))
    Y=case(eq('c',L(p,'ins','hs')),'#tailList')
    A=case('fs',lam('w lo',(cr(Y) if cr else app(*F(lam('cred _',case('[#unConstrData cred]',lam('ct hs',Y))))[1:-1].split(' ',1),'w'))))
    R=case(app('#lessThanEqualsInteger',app(FFF(lam('t _ _ _','[#unIData t]')),'range'),'[#unIData [#headList dl]]'),lam('_','fs'))
    def Z0(d): return case(app(d,app('#unMapData',case('u',L('[#equalsData c]')))),'error','unit')
    if rd: Z=Z0(case('tag',A,R))
    else: Z=Z0(case('[#unConstrData rdm]',lam('tag fs',case('tag',A,R))))
    Z=case('[#dropList 6 t1]',lam('range u',Z))
    g=lam('c dl _ _ _',Z)
    P=case('r2',pur(g) if pur else F(lam('own r3',case('r3',FF(g)))))
    body=FF(lam('ins t1 r1',case('r1',rd(P) if rd else lam('rdm r2',P))))
    save(name,comment,let(defs,body))
F=lambda g: app('F',g)
Fd=lam('g d',case('[#unConstrData d]',lam('_ f',case('f','g'))))
Ld=lam('p d',app(lam('s',case('[#unListData d]','[s s]')),lam('s h t',case('[p h]',case('t','[s s]'),'#headList'))))
FF=lambda g:F(F(g)); FFF=lambda g:F(F(F(g)))
E=lambda g: app('E',g)
build('h0.src','; F,L (same as a7)',F,FF,FFF,[('F',Fd),('L',Ld)])
build('h1.src','; F,L,E: E = F twice',F,E,lambda g:E(F(g)),[('F',Fd),('E',lam('g','[F [F g]]')),('L',Ld)])
U=lambda g: app('U',g)
build('h2.src','; U,F,L: U feeds (tag, fields), F is built on U',F,FF,FFF,
 [('U',lam('g d',case('[#unConstrData d]','g'))),('F',lam('g',U(lam('_ f',case('f','g'))))),('L',Ld)],
 rd=lambda P:U(lam('tag fs r2',P)), cr=lambda Y:app('F',U(lam('ct hs _',Y)),'w'))
Q=lambda g: app('Q',g)
build('h3.src','; F,Q,L: Q feeds the first field, then the fields of the second',F,FF,FFF,
 [('F',Fd),('Q',lam('g',F(lam('x y',case('y',F('[g x]')))))),('L',Ld)],
 inp=lambda B:Q(lam('r _ r2 _',case(eq('own','r'),'false',B))), pur=lambda g:Q(lam('own',F(g))))
