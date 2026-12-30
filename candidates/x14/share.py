"""share.py FILE..: every way to name a piece of code used in two or more places (anti-unification with up to 3 holes, eta forms included). Prints the net change in bits."""
import sys,itertools; from lay import *
def go(t,d,o,p=()):
    o.append((t,d,p)); k=t[0]
    ks=[] if k in("var","builtin","con","error","const") else []
    for i,x in enumerate(t[1:]):
        if isinstance(x,tuple) and x and isinstance(x[0],str) and x[0] in K: go(x,d+(k=="lam"),o,p+(i,))
        elif isinstance(x,(list,tuple)) and k in("case","constr") :
            for j,y in enumerate(x): go(y,d,o,p+(i,j))
K={"var","lam","app","force","delay","builtin","error","case","constr","con","const"}
def sz(t):
    k=t[0]
    if k in("var","ovar"): return 12
    if k=="lam": return 4+sz(t[1])
    if k=="app": return 4+sz(t[1])+sz(t[2])
    if k=="case": return 5+sz(t[1])+sum(1+sz(b) for b in t[2])
    if k=="constr": return 13+sum(1+sz(b) for b in t[2])
    if k=="hole": return 12
    if k=="force": return sz(t[1]) if t[1][0] in("builtin","force") else 4+sz(t[1])
    return uplc.bits(t,0) if not (k=="builtin") else 11+4*uplc.FORCES.get(t[1],0)
def fv(t,d=0):
    k=t[0]
    if k=="var": return {t[1]-d} if t[1]>=d else set()
    if k=="lam": return fv(t[1],d+1)
    if k in("app",): return fv(t[1],d)|fv(t[2],d)
    if k in("case","constr"):
        s=fv(t[1],d) if k=="case" else set()
        for b in t[2]: s|=fv(b,d)
        return s
    if k=="force": return fv(t[1],d)
    return set()
def au(a,b,da,db,n,hs):
    """common pattern of a and b; n = binders of the pattern so far; variables bound outside match only by level"""
    if a[0]==b[0]:
        k=a[0]
        if k=="var":
            if a[1]<n and a[1]==b[1]: return a
            if a[1]>=n and b[1]>=n and (da+n-1-a[1])==(db+n-1-b[1]) : return ("ovar",da+n-1-a[1])
        elif k=="lam":
            r=au(a[1],b[1],da,db,n+1,hs); return r and ("lam",r)
        elif k=="app":
            x=au(a[1],b[1],da,db,n,hs); y=au(a[2],b[2],da,db,n,hs) if x else None
            if x and y: return ("app",x,y)
            return None
        elif k in("case","constr") and len(a[2])==len(b[2]) and (k=="case" or a[1]==b[1]):
            x=au(a[1],b[1],da,db,n,hs) if k=="case" else a[1]
            if x is None: return None
            ys=[au(p,q,da,db,n,hs) for p,q in zip(a[2],b[2])]
            return None if None in ys else (k,x,ys)
        elif a==b and k!="var": return a
    fa,fb=fv(a),fv(b)
    if any(v<n for v in fa|fb): return None
    A=(da,sh(a,-n)); B=(db,sh(b,-n))
    for i,(x,y) in enumerate(hs):
        if x==A and y==B: return ("hole",i)
    hs.append((A,B)); return ("hole",len(hs)-1)
def sh(t,by,d=0):
    k=t[0]
    if k=="var": return ("var",t[1]+by) if t[1]>=d else t
    if k=="lam": return ("lam",sh(t[1],by,d+1))
    if k=="app": return ("app",sh(t[1],by,d),sh(t[2],by,d))
    if k=="case": return ("case",sh(t[1],by,d),tuple(sh(b,by,d) for b in t[2]))
    if k=="constr": return ("constr",t[1],tuple(sh(b,by,d) for b in t[2]))
    if k=="force": return ("force",sh(t[1],by,d))
    return t
def text(p,n=0):
    k=p[0]
    if k=="hole": return "?%d"%p[1]
    if k=="var": return "b%d"%(n-1-p[1])
    if k=="ovar": return "OUT%d"%p[1]
    if k=="lam": return "(\\ b%d %s)"%(n,text(p[1],n+1))
    if k=="app": return "[%s %s]"%(text(p[1],n),text(p[2],n))
    if k in("case","constr"): return "(%s %s %s)"%(k,text(p[1],n) if k=="case" else p[1]," ".join(text(b,n) for b in p[2]))
    if k=="builtin": return "#"+p[1]
    if k=="force": return text(p[1],n)
    return "error" if k=="error" else str(p[-1])[:12]
def match(p,t,dt,n,m,cov=None,at=()):
    k=p[0]
    if cov is not None and k!='hole': cov.append(at)
    if k=="hole":
        if any(v<n for v in fv(t)): return False
        x=sh(t,-n)
        if p[1] in m: return m[p[1]]==x
        m[p[1]]=x; return True
    if k=="ovar": return t[0]=="var" and t[1]>=n and dt+n-1-t[1]==p[1]
    if k!=t[0]: return False
    if k=="var": return t[1]==p[1]
    if k=="lam": return match(p[1],t[1],dt,n+1,m,cov,at+(0,))
    if k=="app": return match(p[1],t[1],dt,n,m,cov,at+(0,)) and match(p[2],t[2],dt,n,m,cov,at+(1,))
    if k=="case": return len(p[2])==len(t[2]) and match(p[1],t[1],dt,n,m,cov,at+(0,)) and all(match(a,b,dt,n,m,cov,at+(1,j)) for j,(a,b) in enumerate(zip(p[2],t[2])))
    if k=="constr": return p[1]==t[1] and len(p[2])==len(t[2]) and all(match(a,b,dt,n,m,cov,at+(1,j)) for j,(a,b) in enumerate(zip(p[2],t[2])))
    return p==t
def cl(t):
    k=t[0]
    if k=="var": return ("var",t[1])
    if k=="lam": return ("lam",cl(t[1]))
    if k=="app": return ("app",cl(t[1]),cl(t[2]))
    if k=="force": return cl(t[1])
    if k=="case": return ("case",cl(t[1]),tuple(cl(b) for b in t[2]))
    if k=="constr": return ("constr",t[1],tuple(cl(b) for b in t[2]))
    return tuple(t)
for f in sys.argv[1:]:
    t=cl(uplc.parse(open(f).read())); o=[]; go(t,0,o); res={}
    for (a,da,pa),(b,db,pb) in itertools.combinations(o,2):
        if a[0]!=b[0] or sz(a)<16: continue
        hs=[]; p=au(a,b,da,db,0,hs)
        if not p or p[0]=="hole" or len(hs)>3: continue
        key=text(p)
        if key in res: continue
        d=sz(p)+4*len(hs); 
        # occurrences, greedy outermost, no overlap
        used=set(); save=0; n=0
        for u,du,pu in o:
            m={}; cov=[]
            if match(p,u,du,0,m,cov,pu) and not used&set(cov):
                g=sz(p)+sum(sz(x)*1-12*0 for x in m.values())-12*0
                full=sz(u); use=12+sum(4+sz(m[i]) for i in range(len(hs)))
                if full-use>0: save+=full-use; n+=1; used|=set(cov)
        res[key]=(d+8-save,n,len(hs),d)
    print(f,len(o),"subterms",len(res),"patterns")
    for k,v in sorted(res.items(),key=lambda x:x[1][0])[:14]: print("  net %+d bits, %d uses, %d holes, definition %d: %s"%(*v,k[:150]))
