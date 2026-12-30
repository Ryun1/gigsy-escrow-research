import sys; sys.path.insert(0,'lab'); import uplc
def pads(t,at=24,out=None):
    k=t[0]
    if k=="var": return at+4+uplc.varint(t[1]+1)
    if k in("lam","force","delay"): return pads(t[1],at+4,out)
    if k=="app": return pads(t[2],pads(t[1],at+4,out),out)
    if k in("case","constr"):
        at=pads(t[1],at+4,out) if k=="case" else at+4+uplc.varint(t[1])
        for b in t[2]: at=pads(b,at+1,out)
        return at+1
    if k=="con" and t[1] in("data","bytes"): a=at+10; out.append((a//8+1)*8-a)
    return uplc.bits(t,at)
for f in sys.argv[1:]:
    o=[]; t=uplc.parse(open(f).read()); e=pads(t,24,o); print(f,'bits',e,'pads',o)
