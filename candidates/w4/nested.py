"""nested.py FILE..: awards and refunds whose datum's first field is a record around the poster's key (Constr 0 [key]). The reference refuses them all."""
import sys; sys.path[:0]=['lab/r2','lab']
import engine as E, gen, price
D=E.D; cfg=gen.load_config('round2'); aw,rf=price.contexts(cfg); ref=gen.reference(cfg)
def swap(d,a,b):
    if d.key==a.key: return b
    if d.k=='C': return D('C',(d.v[0],[swap(x,a,b) for x in d.v[1]]))
    if d.k=='L': return D('L',[swap(x,a,b) for x in d.v])
    if d.k=='M': return D('M',[(swap(x,a,b),swap(y,a,b)) for x,y in d.v])
    return d
def mut(c):
    datum=c.v[1][2].v[1][1].v[1][0]; t,f=datum.v
    return swap(c,datum,D('C',(t,[D('C',(0,[f[0]])),*f[1:]])))
def ctx(r): return next(x for x in (r if isinstance(r,(list,tuple)) else [r]) if isinstance(x,D))
def verdict(p,c):
    if hasattr(p,'f'): return E.run(p.f,c) is not None
    return p.answer([c])
for f in [None,*sys.argv[1:]]:
    p=ref if f is None else E.Program(f)
    g=lambda c: E.run(E.comp(p.term),c) is not None
    print(f or 'reference', *[(n,sum(map(g,[ctx(r) for r in l])),'plain pass,',sum(map(g,[mut(ctx(r)) for r in l])),'nested pass of',len(l)) for n,l in (('award',aw),('refund',rf))])
