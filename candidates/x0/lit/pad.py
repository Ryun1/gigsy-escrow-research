"""where the padding goes: bits before the data constant, its pad, bits after, final filler"""
import sys; sys.path.insert(0,'lab')
import uplc
def walk(t,at,out):
    k=t[0]
    if k=="con" and t[1]=="data":
        s=at+10; e=(s//8+1)*8; out.append((at,e-s))
    if k in("lam","force","delay"): return walk(t[1],at+4,out)
    if k=="app": return walk(t[2],walk(t[1],at+4,out),out)
    if k in("case","constr"):
        at=walk(t[1],at+4,out) if k=="case" else at+4+uplc.varint(t[1])
        for b in t[2]: at=walk(b,at+1,out)
        return at+1
    return uplc.bits(t,at)
for f in sys.argv[1:]:
    t=uplc.parse(open(f).read()); o=[]; e=walk(t,24,o)
    print(f, "bits",e,"consts (at,pad)",o,"final filler",(e//8+1)*8-e,"bytes",uplc.size(t))
