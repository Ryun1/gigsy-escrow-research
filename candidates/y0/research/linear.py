"""Affine variant of synth.py: every free variable is used exactly once, bound ones at most once. Counts first, then lists."""
import sys,time,itertools
from functools import lru_cache
import synth as S
from synth import F,D,L,P,I,M,Q,X,ev
O,U='O','U'
BASE=[D,L,P,I,M,Q,O]
def bl(g):
    r=S.builtins(g)
    for l in (L,M):
        if g==F(l,O): r.append(('#nullList',15))
    return r
def subs(c):
    n=len(c)
    for m in range(1<<n): yield tuple(c[i] for i in range(n) if m>>i&1),tuple(c[i] for i in range(n) if not m>>i&1)
CNT=[0]
@lru_cache(None)
def gen(g,c,n):
    """c: sorted tuple of (type,id) all used once. bound ids are fresh by depth"""
    r=[]
    if n<4 or n<12*len(c): return r
    if n==4 and not c: r.append(('err',))
    if n==12 and len(c)==1 and c[0][0]==g: r.append(('v',c[0][1]))
    if not c:
        r+=[(b,) for b,k in bl(g) if k==n]
        if g==I and n==18: r+=[('i',0),('i',1)]
        if g==U and n==10: r.append(('unit',))
        if g==O and n==11: r+=[('i',0),('i',1)]
    if g[0]=='F' and n>=8:
        r+=[('lam',None,b) for b in gen(g[2],c,n-4)]
        i=max([x[1] for x in c]+[9])+1
        r+=[('lam',i,b) for b in gen(g[2],c+((g[1],i),),n-4)]
    if n>=19:
        for a,b in subs(c):
            la,lb=max(11,12*len(a)),max(11,12*len(b))
            for t in BASE:
                for k in range(la,n-4-lb+1):
                    xs=gen(t,b,n-4-k)
                    if not xs: continue
                    r+=[('app',f,x) for f in gen(F(t,g),a,k) if f[0] not in('err','lam') for x in xs if x[0]!='err']
            for s,brs in ((P,(F(I,L,g),)),(Q,(F(D,D,g),)),(L,(F(D,L,g),)),(M,(F(Q,M,g),)),(I,(g,)),(O,(g,)),(I,(g,g)),(O,(g,g)),(L,(F(D,L,g),g)),(M,(F(Q,M,g),g))):
                o=5+len(brs)
                for k in range(la,n-o-3):
                    ss=[x for x in gen(s,a,k) if x[0] not in('err','i')]
                    if not ss: continue
                    m=n-o-k
                    if len(brs)==1: r+=[('case',x,z) for x in ss for z in gen(brs[0],b,m) if z[0]!='err']
                    else:
                        for c1,c2 in subs(b):
                            for j in range(max(4,12*len(c1)),m-max(4,12*len(c2))+1):
                                z2=gen(brs[1],c2,m-j)
                                if z2: r+=[('case',x,z,y) for x in ss for z in gen(brs[0],c1,j) for y in z2 if not(z[0]==y[0]=='err')]
    return r
S.AR['#nullList']=1; _c=S.call
S.call=lambda b,a: (a[0]==()) if b=='#nullList' else _c(b,a)
def ev(t,e):
    k=t[0]
    if k=='v': return e[t[1]]
    if k=='err': raise X
    if k=='unit': return 'UNIT'
    if k=='i': return t[1]
    if k[0]=='#': return S.cur(k,S.AR[k])
    if k=='lam': return lambda x: ev(t[2],{**e,t[1]:x})
    if k=='app': return S.ap(ev(t[1],e),ev(t[2],e))
    s=ev(t[1],e)
    if isinstance(s,(int,bool)): S.need(0<=int(s)<len(t)-2); return ev(t[2+int(s)],e)
    if s==(): S.need(len(t)==4); return ev(t[3],e)
    if isinstance(s,tuple) and s[0]=='PR': return S.ap(S.ap(ev(t[2],e),s[1]),s[2])
    S.need(isinstance(s,tuple)); return S.ap(S.ap(ev(t[2],e),s[0]),s[1:])
def show(t,nm):
    k=t[0]
    if k=='v': return nm.get(t[1],'b%d'%t[1])
    if k=='err': return 'error'
    if k=='i': return str(t[1])
    if k=='unit': return 'unit'
    if k[0]=='#': return k
    if k=='lam': return '(\\ %s %s)'%('_' if t[1] is None else 'b%d'%t[1],show(t[2],nm))
    if k=='app': return '[%s %s]'%(show(t[1],nm),show(t[2],nm))
    return '(case %s)'%' '.join(show(x,nm) for x in t[1:])
def run(goal,ctx,ex,mx,lo=4):
    nm={i:n for i,(n,_) in enumerate(ctx)}; c=tuple((t,i) for i,(_,t) in enumerate(ctx)); t0=time.time(); tot=0
    for n in range(lo,mx+1):
        ts=gen(goal,c,n); tot+=len(ts); h=[]
        for t in ts:
            for e,w in ex:
                try: g=ev(t,dict(enumerate(e)))
                except X: g='FAIL'
                except (TypeError,IndexError,KeyError): g='FAIL'
                if g!=w: break
            else: h.append(t)
        if h or time.time()-t0>20: print(n,len(ts),'hits',len(h),'%.0fs'%(time.time()-t0),*[show(x,nm) for x in h[:8]],sep='\n   ',flush=True)
        if len(h)>3 or time.time()-t0>240: break
    print('done to',n,'terms',tot,'%.0fs'%(time.time()-t0))
if __name__=='__main__':
    import signal; signal.alarm(int(sys.argv[3]) if len(sys.argv)>3 else 150)
    w,j='wok','j'
    which=sys.argv[1]; mx=int(sys.argv[2])
    if which=='tail':   # rest and extra both empty -> accepted by (case R error unit)
        ex=[(((),()),'UNIT')]+[((a,b),'FAIL') for a in((),(j,),(j,j)) for b in((),(j,),(j,j)) if a or b]
        run(U,(('rest',M),('extra',L)),ex,mx)
    if which=='end':    # fields, tag, rest; c: winner fails-or-true-if-poster ; d: start<=deadline
        c=lambda x: x=='poster'
        ex=[]
        for rest in((),(j,)):
            for d in(False,True):
                for f in((),(w,),(w,j),('poster',),('poster',j)):
                    for tag in((0,) if f else (0,1,2)):
                        ok=(f==(w,) and rest==()) if f else (tag==1 and not d)
                        ex.append(((f,tag,rest,c,d),'UNIT' if ok else 'FAIL'))
        run(U,(('fields',L),('tag',I),('rest',M),('c',F(D,O)),('d',O)),ex,mx,lo=100)
    if which=='end2':   # as end, without rest; and the winner check c already applied to its argument by the redeemer's opener
        c=lambda x: x=='poster'
        ex=[]
        for d in(False,True):
            for f in((),(w,),(w,j),('poster',),('poster',j)):
                for tag in((0,) if f else (0,1,2)):
                    ok=(f==(w,)) if f else (tag==1 and not d)
                    ex.append(((f,tag,c,d),'UNIT' if ok else 'FAIL'))
        run(U,(('fields',L),('tag',I),('c',F(D,O)),('d',O)),ex,mx,lo=90)
    if which=='award':  # award only: winner check b (true = poster), rest, extra
        ex=[((r,e,b),'UNIT' if r==() and e==() and not b else 'FAIL') for r in((),(j,),(j,j)) for e in((),(j,),(j,j)) for b in(False,True)]
        run(U,(('rest',M),('extra',L),('b',O)),ex,mx)
