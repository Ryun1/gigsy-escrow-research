from gen import *
def pads(t,at=24,out=None):
    out=[] if out is None else out; k=t[0]
    if k=='con' and t[1]=='bytes': p=(at+10)%8; out.append(8-p)
    ks=[t[1]] if k in('lam','force','delay') else [t[1],t[2]] if k=='app' else 0
    if ks:
        at+=4
        for c in ks: at=pads(c,at,out)[0]
        return at,out
    if k in('case','constr'):
        at=pads(t[1],at+4,out)[0] if k=='case' else at+12
        for b in t[2]: at=pads(b,at+1,out)[0]
        return at+1,out
    return uplc.bits(t,at),out
seen={}
for o in itertools.permutations(BASE):
    for lc in (0,3,4):
        t=uplc.parse(build({},None,o,lc)); a,p=pads(t); assert a==uplc.bits(t)
        seen.setdefault((lc,a,tuple(p)),'.'.join(o))
for k,v in sorted(seen.items()): print(k,v)
