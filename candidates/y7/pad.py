"""pad.py F..: bits before the Data constant, its padding, bits after, total and spare"""
import sys; sys.path.insert(0,"lab")
import uplc
def find(t,at,out):
    k=t[0]
    if k=="con" and t[1]=="data": p=at+10; out.append((at-24,(p//8+1)*8-p))
    if k in("lam","force","delay"): find(t[1],at+4,out)
    elif k=="app": find(t[1],at+4,out); find(t[2],uplc.bits(t[1],at+4),out)
    elif k in("case","constr"):
        a=at+4 if k=="case" else at+4+uplc.varint(t[1])
        if k=="case": find(t[1],a,out); a=uplc.bits(t[1],a)
        for b in t[2]: find(b,a+1,out); a=uplc.bits(b,a+1)
    return out
for f in sys.argv[1:]:
    t=uplc.parse(open(f).read()); e=uplc.bits(t); print(f, "consts(at,pad)",find(t,24,[]),"total",e-24,"size",uplc.size(t),"spare",8-e%8)
