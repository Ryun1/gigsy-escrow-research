"""attack.py FILE.hex..: hand-built odd transactions, ours against the organiser's, one process. Prints every difference and the dearest budgets."""
import sys, itertools
from g import *
from engine import D
C=lambda t,*f:D('C',(t,list(f))); I=lambda n:D('I',n); B=lambda b:D('B',b); L=lambda *x:D('L',list(x)); M=lambda *x:D('M',list(x))
base=SC[0][0]; tx0,red0,info0=base.v[1]; F=tx0.v[1]
own=info0.v[1][0]; ins=F[0].v; i0=[x for x in ins if x.v[1][0]==own][0]; o0=i0.v[1][1].v[1]; others=[x for x in ins if x is not i0]
addr,val=o0[0],o0[1]; none=C(1); some=lambda x:C(0,x); out=lambda a=addr,v=val,d=None,s=none:C(0,a,v,d,s)
inl=lambda x:C(2,x); H=B(b'\7'*32); wallet=F[2].v[1] if len(F[2].v)>1 else None
key=C(0,C(0,B(b'\1'*28)),none); staked=C(0,addr.v[1][0],some(C(0,C(0,B(b'\2'*28))))); nat=C(0,C(1,B(b'\3'*28)),none)
ada=lambda n:M((B(b''),M((B(b''),I(n))))); tok=M((B(b''),M((B(b''),I(10**7)))),(B(b'\5'*28),M((B(b'x'),I(1)))))
ref=lambda k:C(0,B(bytes([k])*32),I(k)); big=2**200
def ctx(n=0,a=addr,v=val,di=None,si=none,outs=(),extra=(),first=True,reds=1,red=red0,info=None,dat=True):
    me=C(0,own,C(0,a,v,inl(I(n)) if di is None else di,si)); g=list(F); g[0]=L(*([me,*extra] if first else [*extra,me])); g[2]=L(*outs)
    inf=info or C(1,own,some(I(n)) if dat else none); pu=C(1,own)
    g[9]=M((pu,red),*[(C(1,ref(90+j)),I(j)) for j in range(reds-1)]); return C(0,D('C',(0,g)),red,inf)
T={}
def t(name,**k): T[name]=ctx(**k)
W=out(key,ada(5),C(0))
for n in (0,1,-1,-2,41,255,2**63-1,2**64-1,-2**64,big,-big): 
    for dn in (1,0,2,-1): t(f'n={n} step {dn}',n=n,outs=[out(d=inl(I(n+dn))),W])
good=out(d=inl(I(1)))
for nm,o in dict(noout=[],onlywallet=[W],second=[W,good],last=[W]*20+[good],twice=[good,good],twice_apart=[good,W,good],second_wrong=[good,out(v=ada(1),d=C(0))],first_wrong=[out(v=ada(1),d=C(0)),good],hash=[out(d=C(1,H))],nodatum=[out(d=C(0))],
  bytesdat=[out(d=inl(B(b'\1')))],listdat=[out(d=inl(L(I(1))))],constrdat=[out(d=inl(C(0,I(1))))],mapdat=[out(d=inl(M((I(1),I(1)))))],script=[out(d=inl(I(1)),s=some(H))],more=[out(v=ada(10**9),d=inl(I(1)))],less=[out(v=ada(1),d=inl(I(1)))],tokened=[out(v=tok,d=inl(I(1)))],
  staked=[out(staked,d=inl(I(1)))],good_and_staked=[good,out(staked,d=inl(I(1)))],sibling_script=[out(nat,d=inl(I(1)))]).items():
    t('outs '+nm,outs=o)
    t('outs, staked input '+nm,a=staked,outs=[C(0,staked,*x.v[1][1:]) if x.v[1][0]==addr else x for x in o])
wal=C(0,ref(1),W); natin=C(0,ref(2),out(nat,val,inl(I(0)))); samehash=C(0,C(0,own.v[1][0],I(own.v[1][1].v+1)),W)
for nm,e in dict(alone=[],wallets=[wal]*3,native=[natin],sametx=[samehash]).items():
    for f in (True,False): t(f'inputs {nm} first={f}',extra=e,first=f,outs=[good,W])
for r in (I(0),C(5,I(1)),L(),M(),B(b''),C(0,own)): t(f'redeemer {r}',red=r,outs=[good])
for r in (2,3): t(f'{r} redeemers',reds=r,outs=[good])
t('hashed input datum',di=C(1,H),outs=[good]); t('hashed input, hashed output',di=C(1,H),outs=[out(d=C(1,H))]); t('no datum',di=C(0),dat=False,outs=[good]); t('input reference script',si=some(H),outs=[good]); t('input tokens kept',v=tok,outs=[out(v=tok,d=inl(I(1)))]); t('input tokens lost',v=tok,outs=[good])
cr=addr.v[1][0]
for nm,inf in dict(mint=C(0,B(b'\3'*28)),withdraw=C(2,cr),cert=C(3,I(0),C(0,cr,none)),cert_int=C(3,I(0),C(4,cr,I(0))),vote_cc=C(4,C(0,cr)),vote_drep=C(4,C(1,cr)),vote_pool=C(4,C(2,B(b'\3'*28))),proposal=C(5,I(0),C(0,I(0),addr,C(6)))).items(): t('as '+nm,info=inf,outs=[good])
t('400 inputs, 250 outputs',extra=[C(0,ref(3),W)]*400,first=False,outs=[W]*250+[good])
def run(p,c):
    engine.C_[0]=0
    try: r=engine.run(p.f,c)
    except engine.Over: return False,engine.C_[0]
    return r is not None, engine.C_[0]
if __name__=='__main__':
    ref_=engine.Program(str(R/'lab/c3/work/counter.ref.hex')); ps=[engine.Program(f) for f in sys.argv[1:]]; bad=0; yes=0
    for n,c in T.items():
        w,_=run(ref_,c); yes+=w
        for p in ps:
            g,co=run(p,c)
            if g!=w: bad+=1; print('DIFFERENT',p.name,n,'theirs',w,'ours',g)
            if n[0]=='4': print(n,'allowed' if g else 'refused','mem',co//engine.MEM,'cpu',co%engine.MEM)
    print(len(T),'transactions,',yes,'allowed by theirs,',bad,'differences')
