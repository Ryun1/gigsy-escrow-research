"""Inline every helper, then let a beam search pick the best set of helpers from scratch."""
import sys; sys.path.insert(0,'candidates/x4')
from cse import *
def occ(t,n): return sum(1 for s in subs(t) if s==('v',n))
def red(t):       # beta for used-once or variable arguments (order of evaluation ignored: sizes only)
    if t[0] in 'xvh': return t
    if t[0]=='l': return ('l',t[1],red(t[2]))
    t=(t[0],*[red(x) if isinstance(x,tuple) else x for x in t[1:]])
    if t[0]=='a' and t[1][0]=='l' and (occ(t[1][2],t[1][1])<=1 or t[2][0]=='v'): return red(subst_fresh(t[1][2],t[1][1],t[2]))
    return t
def top(t,n):
    for _ in range(n): t=subst_fresh(t[1][2],t[1][1],t[2])
    return t if NORED else red(t)
def apply(t,p):   # replace instances
    f=next(C); n=1+max([s[1] for s in subs(p) if s[0]=='h'],default=-1)
    def go(t):
        h={}
        if match(p,t,h,[]):
            r=('v',f)
            for i in range(n): r=('a',r,go(h[i]))
            return r
        if t[0] in 'xvh': return t
        return (t[0],*[go(x) if isinstance(x,tuple) else x for x in t[1:]])
    b=go(t); hs=[next(C) for _ in range(n)]
    def un(p,m={}):
        if p[0]=='h': return ('v',hs[p[1]])
        if p[0]=='v': return ('v',m[p[1]]) if isinstance(p[1],tuple) else p
        if p[0]=='l': k=next(C); return ('l',k,un(p[2],{**m,p[1]:k}))
        if p[0]=='x': return p
        return (p[0],*[un(x,m) if isinstance(x,tuple) else x for x in p[1:]])
    d=un(p)
    for x in reversed(hs): d=('l',x,d)
    d=eta(d)
    if fv(d)-GL: return None      # needs a local: would have to be bound lower down; cost is the same, skip in the beam
    return ('a',('l',f,b),d)
def eta(t):
    while t[0]=='l' and t[2][0]=='a' and t[2][2]==('v',t[1]) and t[1] not in fv(t[2][1]): t=t[2][1]
    return t
GL=set(); NORED=len(sys.argv)>5
def run(t,width=10,depth=5):
    beam=[(size(t),t,[])]; best=beam[0]
    for d in range(depth):
        new={}
        for s,t,h in beam:
            for g,n,k,p in templates(t)[:width]:
                q=apply(t,p)
                if q is None: continue
                z=size(q); new.setdefault(repr(alpha(q)),(z,q,h+[(g,n,show(p)[:120])]))
        beam=sorted(new.values(),key=lambda x:x[0])[:width]
        if not beam: break
        print(' depth',d+1,[b[0] for b in beam][:8],flush=True)
        if beam[0][0]<best[0]: best=beam[0]
    print('best',best[0]); [print('  ',x) for x in best[2]]
if __name__=='__main__':
    t=conv(uplc.parse(open(sys.argv[1]).read())); print(sys.argv[1],size(t)); t=top(t,int(sys.argv[2])); print('inlined',size(t)); run(t,int(sys.argv[3]),int(sys.argv[4]))
