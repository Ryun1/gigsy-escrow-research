"""adj.py FILE..: price with padding taken out, for comparing shapes (5.5 a bit + run time)."""
import sys; sys.path[:0]=['lab','lab/r2']
import uplc, engine, price, gen
cfg=gen.load_config('round2'); aw,rf=price.contexts(cfg)
def pads(t,at):
    k=t[0]
    if k=='con' and t[1]=='data': return uplc.bits(t,at), 8-(at+10)%8-1
    if k in('lam','force','delay'): return pads(t[1],at+4)
    if k=='app':
        a,p=pads(t[1],at+4); b,q=pads(t[2],a); return b,p+q
    if k in('case','constr'):
        p=0
        if k=='case': at,p=pads(t[1],at+4)
        else: at+=12
        for b in t[2]: at,q=pads(b,at+1); p+=q
        return at+1,p
    return uplc.bits(t,at),0
for f in sys.argv[1:]:
    t=uplc.parse(open(f).read()); b,p=pads(t,24); s=engine.score(engine.Program(f),aw)
    if not s: print(f,'FAILS'); continue
    ex=s['award']-44*s['bytes']; print(f"{f.split('/')[-1]:14} award {s['award']} bits {b} waste {p} exec {ex} steps {s['steps']:.0f} ideal {5.5*(b-p)+ex:.0f}")
