"""Entropy of a term's flat nodes under order-0 and context models. usage: entropy.py FILE..  (model tables are NOT charged: these are lower bounds for a packer)"""
import sys, math; from collections import Counter, defaultdict; sys.path.insert(0,'lab'); import cost, uplc
def walk(t, scope=(), ctx=('top',), out=None):
    """(kind, payload symbol, flat bits, context) in prefix order; ctx = (parent kind, child slot, grandparent)"""
    out = [] if out is None else out; k = t[0]; force=0
    if k == 'force' and t[1][0]=='builtin': out.append(('builtin', t[1][1], 15, ctx)); return out
    if k == 'force' and t[1][0]=='force': out.append(('builtin', t[1][1][1], 19, ctx)); return out
    ch = lambda i: (k, i, ctx[0])
    if k == 'var': out.append((k, scope[-1-t[1]] , 12, ctx)); return out
    if k == 'lam': out.append((k, '', 4, ctx)); return walk(t[1], scope+(f"{t[2]}@{len(scope)}",), ch(0), out)
    if k == 'app': out.append((k, '', 4, ctx)); walk(t[1], scope, ch(0), out); return walk(t[2], scope, ch(1), out)
    if k == 'builtin': out.append((k, t[1], 11, ctx)); return out
    if k == 'con': out.append((k, repr(t[2]), None, ctx)); return out
    if k == 'error': out.append((k,'',4,ctx)); return out
    if k == 'case':
        out.append((f'case{len(t[2])}', '', 5+len(t[2]), ctx)); walk(t[1], scope, ch(0), out)
        for i,b in enumerate(t[2]): walk(b, scope, ch(1), out)
        return out
    raise Exception(k)
def H(c): n=sum(c.values()); return -sum(v*math.log2(v/n) for v in c.values())
def Hc(pairs):
    d=defaultdict(Counter)
    for c,s in pairs: d[c][s]+=1
    return sum(H(c) for c in d.values())
def adaptive(pairs, alpha):
    """bits when the decoder has to learn the model as it goes (KT-style, known alphabet)"""
    d=defaultdict(Counter); b=0
    for c,s in pairs: b-=math.log2((d[c][s]+.5)/(sum(d[c].values())+.5*alpha)); d[c][s]+=1
    return b
def debruijn(t):
    r=[]
    def go(t):
        k=t[0]
        if k=='var': r.append(t[1])
        elif k in('lam','force','delay'): go(t[1])
        elif k=='app': go(t[1]); go(t[2])
        elif k=='case': go(t[1]); [go(b) for b in t[2]]
    go(t); return r
if __name__=="__main__":
    for p in sys.argv[1:]:
        t=cost.load(p); w=walk(t); n=len(w); tot=uplc.bits(t)-24
        print(f"== {p}: {tot} bits without the version, {n} nodes (a builtin with its forces is one) = {tot/n:.2f} a node")
        ks=Counter(k for k,*_ in w); print("  kinds", dict(ks)); print("  builtins", dict(Counter(s for k,s,*_ in w if k=='builtin'))); print("  vars", dict(Counter(s for k,s,*_ in w if k=='var').most_common()))
        kind=[(None,k) for k,*_ in w]; par=[(c[0],k) for k,_,_,c in w]; par2=[(c,k) for k,_,_,c in w]
        db=debruijn(t); names=[s for k,s,*_ in w if k=='var']; bi=[s for k,s,*_ in w if k=='builtin']; cons=[s for k,s,*_ in w if k=='con']
        # scope-uniform: log2 of the number of binders in scope at each variable
        sc=[]
        def go(t,d):
            k=t[0]
            if k=='var': sc.append(d)
            elif k=='lam': go(t[1],d+1)
            elif k in('force','delay'): go(t[1],d)
            elif k=='app': go(t[1],d); go(t[2],d)
            elif k=='case': go(t[1],d); [go(b,d) for b in t[2]]
        go(t,0)
        z=lambda xs: H(Counter(xs))
        print(f"  shape: order-0 {z([k for _,k in kind]):.0f}, given parent {Hc(par):.0f}, given parent+slot+grandparent {Hc(par2):.0f}; learned on the fly, parent {adaptive(par,len(ks)):.0f}")
        print(f"  {len(names)} vars at 12 bits = {12*len(names)}: by name {z(names):.0f}, by de Bruijn index {z(db):.0f}, uniform over scope {sum(math.log2(d) for d in sc):.0f}; learned index {adaptive([(None,x) for x in db],20):.0f}")
        print(f"  {len(bi)} builtins = {sum(b for k,_,b,_ in w if k=='builtin')} bits: order-0 {z(bi):.0f}; learned over 16 names {adaptive([(None,x) for x in bi],16):.0f}; {len(cons)} constants {cons}")
        lo=Hc(par2)+z(names)+z(bi); o0=z([k for _,k in kind])+z(db)+z(bi); le=adaptive(par,len(ks))+adaptive([(None,x) for x in db],20)+adaptive([(None,x) for x in bi],16)+20
        print(f"  TOTAL free tables, best context {lo:.0f} ({lo/n:.2f} a node); order-0 {o0:.0f} ({o0/n:.2f}); learned {le:.0f} ({le/n:.2f})")
