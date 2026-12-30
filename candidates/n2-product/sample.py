"""random valid products of both lines against the real contract: are the compatibility rules right?"""
import sys,random; sys.path[:0]=['candidates/n2-product','lab','candidates/auto']
import gen,gen2,core,uplc
S=core.suite(150,5)
for g,n in((gen,150),(gen2,150)):
    R=random.Random(9); bad={}; m=0
    while m<n:
        o={k:R.choice(v) for k,v in g.OPT.items()}
        if not g.valid(o): continue
        m+=1; f=core.comp(core.named(uplc.parse(g.text(o)))); d=sum(core.allowed(f,c)!=w for c,w in S)
        if d: bad[tuple(v for k,v in o.items() if v!=g.OPT[k][0])]=d
    print(g.__name__,n,"products on",len(S),"cases, with differences:",len(bad)); [print("  ",d,k) for k,d in list(bad.items())[:12]]
