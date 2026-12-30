"""Type-directed enumeration of every UPLC term up to a bit limit, tested against examples. synth.py TARGET MAXBITS"""
import sys,time
from functools import lru_cache
sys.setrecursionlimit(10000)
F=lambda *a: a[0] if len(a)==1 else ('F',a[0],F(*a[1:]))
D,L,P,I,M,Q,T='D','L','P','I','M','Q','T'
BASE=[D,L,P,I,M,Q]
def elem(l): return {L:D,M:Q}[l]
def builtins(g):
    out=[]
    for l in (L,M):
        if g==F(l,elem(l)): out.append(('#headList',15))
        if g==F(l,l): out.append(('#tailList',15))
        if g==F(I,l,l): out.append(('#dropList',15))
    if g==F(D,P): out.append(('#unConstrData',11))
    if g==F(D,L): out.append(('#unListData',11))
    if g==F(D,M): out.append(('#unMapData',11))
    if g==F(P,I) or g==F(Q,D): out.append(('#fstPair',19))
    if g==F(P,L) or g==F(Q,D): out.append(('#sndPair',19))
    if g==F(I,L,D): out.append(('#constrData',11))
    if g==F(D,L,L): out.append(('#mkCons',15))
    return out
POLY=False
def spolys(g):  # open1 : (D->L->t)->D->t
    return POLY and g[0]=='F' and g[1][0]=='F' and g[2][0]=='F' and g[1][1]==D and g[1][2][0]=='F' and g[1][2][1]==L and g[2][1]==D and g[1][2][2]==g[2][2]
@lru_cache(None)
def gen(g,ctx,n):
    """all terms of type g, exactly n bits"""
    r=[]
    if n<=3: return r
    if n==4: r.append(('err',))
    if n==12:
        r+= [('v',i) for i,t in enumerate(ctx) if t==g]
        if spolys(g): r.append(('open',))
    r+=[(b,) for b,c in builtins(g) if c==n]
    if n==18 and g==I: r+=[('i',0),('i',1)]
    if g[0]=='F' and n>=8: r+=[('lam',b) for b in gen(g[2],ctx+(g[1],),n-4)]
    if n>=4+4+11:
        args=list(BASE)
        if POLY and g[0]=='F' and g[1]==D: args.append(F(D,L,g[2]))
        for a in args:
            for k in range(11,n-4-11+1):
                xs=gen(a,ctx,n-4-k)
                if not xs: continue
                fs=gen(F(a,g),ctx,k)
                r+=[('app',f,x) for f in fs for x in xs if x[0]!='err' and f[0]!='err']
        # case
        for s,brs in ((P,(F(I,L,g),)),(Q,(F(D,D,g),)),(L,(F(D,L,g),)),(M,(F(Q,M,g),)),(I,(g,)),(I,(g,g)),(L,(F(D,L,g),g))):
            o=5+len(brs)
            for k in range(12,n-o-3):
                ss=[x for x in gen(s,ctx,k) if x[0]!='err']
                if not ss: continue
                rest=n-o-k
                if len(brs)==1: r+=[('case',x,b) for x in ss for b in gen(brs[0],ctx,rest) if b[0]!='err']
                else:
                    for j in range(4,rest-3):
                        b2=gen(brs[1],ctx,rest-j)
                        if b2: r+=[('case',x,b,c) for x in ss for b in gen(brs[0],ctx,j) for c in b2]
    return r
class X(Exception): pass
def need(c):
    if not c: raise X
AR={'#headList':1,'#tailList':1,'#dropList':2,'#unConstrData':1,'#unListData':1,'#unMapData':1,'#fstPair':1,'#sndPair':1,'#constrData':2,'#mkCons':2}
def call(b,a):
    if b=='#headList': need(a[0]); return a[0][0]
    if b=='#tailList': need(a[0]); return a[0][1:]
    if b=='#dropList': return a[1][max(a[0],0):]
    if b=='#unConstrData': need(a[0][0]=='C'); return (a[0][1],a[0][2])
    if b=='#unListData': need(a[0][0]=='Ls'); return a[0][1]
    if b=='#unMapData': need(a[0][0]=='Mp'); return a[0][1]
    if b=='#fstPair': return a[0][0]
    if b=='#sndPair': return a[0][1]
    if b=='#constrData': return ('C',a[0],a[1])
    if b=='#mkCons': return (a[0],)+a[1]
def cur(b,n,got=()): return call(b,got) if n==0 else (lambda x: cur(b,n-1,got+(x,)))
def ap(f,x): need(callable(f)); return f(x)
def ev(t,e):
    k=t[0]
    if k=='v': return e[t[1]]
    if k=='err': raise X
    if k=='i': return t[1]
    if k=='open': return lambda kk: lambda x: opn(kk,x)
    if k[0]=='#': return cur(k,AR[k])
    if k=='lam': return lambda x: ev(t[1],e+(x,))
    if k=='app': return ap(ev(t[1],e),ev(t[2],e))
    s=ev(t[1],e)
    if isinstance(s,int): need(0<=s<len(t)-2); return ev(t[2+s],e)
    if isinstance(s,tuple) and len(s)==2 and (isinstance(s[0],int) or t[-1]==() ): return ap(ap(ev(t[2],e),s[0]),s[1])
    if s==(): need(len(t)==4); return ev(t[3],e)
    return ap(ap(ev(t[2],e),s[0]),s[1:])
def opn(kk,x): need(isinstance(x,tuple) and x[0]=='C'); f=x[2]; need(f); return ap(ap(kk,f[0]),f[1:])
def show(t,names):
    k=t[0]
    if k=='v': return names[t[1]]
    if k=='err': return 'error'
    if k=='i': return str(t[1])
    if k=='open': return 'open1'
    if k[0]=='#': return k
    if k=='lam': n='abcdefgh'[len(names)%8]+str(len(names)); return '(\\ %s %s)'%(n,show(t[1],names+[n]))
    if k=='app': return '[%s %s]'%(show(t[1],names),show(t[2],names))
    return '(case %s)'%' '.join(show(x,names) for x in t[1:])
B=lambda s:('B',s); C=lambda n,*a:('C',n,tuple(a))
first=lambda x: opn(lambda a: lambda _: a,x)
def target(name):
    global POLY
    k1,k2,s1=B('k1'),B('k2'),C(1,)
    fail='FAIL'
    if name=='open':
        K=lambda a: lambda r: ('K',a,r)
        return T,(F(D,L,T),D),['k','x'],[((K,C(t,k1,k2,s1)),('K',k1,(k2,s1))) for t in (0,1,2)]+[((K,C(5,k2)),('K',k2,()))]
    if name=='E':
        POLY=True
        A=lambda c:C(0,c,s1)
        return D,(F(D,D),D),['first','w'],[((first,A(C(0,k1))),k1),((first,A(C(0,k2))),k2),((first,A(C(1,k1))),fail),((first,C(0,C(0,k1),C(0,C(0,C(0,k2))))),k1)]
    if name in('V','Vh'):
        POLY=True
        o=lambda v,r:C(0,C(0,C(1,k1),s1),v,C(2,B('d')),r)
        ex=[(o(('Mp',((k1,k2),)),s1),('Mp',((k1,k2),))),(o(('Mp',((k2,k2),)),C(0,k1)),('Mp',((k2,k2),)))]
        rf=C(0,k1,('B','n'))
        if name=='V': return D,(F(D,D),D,L),['first','r','res'],[((first,rf,(a,)),b) for a,b in ex]
        return D,(F(D,D),D),['first','h'],[((first,C(0,rf,a)),b) for a,b in ex]
    if name=='start':
        POLY=True
        R=lambda x:C(0,C(0,C(1,x),C(1)),C(0,C(2),C(1)))
        return D,(F(D,D),D),['first','range'],[((first,R(k1)),k1),((first,R(k2)),k2)]
    if name=='out':
        t=(k1,('Ls',(k2,)),s1,k2,k1)
        return D,(L,),['txr'],[((t,),t[1])]
if __name__=='__main__':
    g,ctx,names,ex=target(sys.argv[1]); mx=int(sys.argv[2]); t0=time.time(); tot=0
    for n in range(4,mx+1):
        ts=gen(g,ctx,n); tot+=len(ts); hits=[]
        for t in ts:
            ok=True
            for e,want in ex:
                try: got=ev(t,e)
                except X: got='FAIL'
                except (TypeError,IndexError,KeyError): ok=False;break
                if got!=want: ok=False;break
            if ok: hits.append(t)
        if hits or len(ts)>200000: print(n,len(ts),'hits',len(hits),*[show(h,names) for h in hits[:6]],sep='\n   ',flush=True)
        if time.time()-t0>200: print('stopped at',n,tot); break
    print(sys.argv[1],'done to',n,'bits; terms',tot,'%.0fs'%(time.time()-t0))
