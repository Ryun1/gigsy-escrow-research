import sys; sys.path[:0]=["lab"]
import uplc
def pads(t,at=24):
    o=[]
    def go(t,at):
        k=t[0]
        if k in("lam","force","delay"): return go(t[1],at+4)
        if k=="app": return go(t[2],go(t[1],at+4))
        if k in("case","constr"):
            at=go(t[1],at+4) if k=="case" else at+4+uplc.varint(t[1])
            for x in t[2]: at=go(x,at+1)
            return at+1
        if k=="con" and t[1]=="data": o.append(8-(at+10)%8)
        return uplc.bits(t,at)
    e=go(t,at); return o,e
for f in sys.argv[1:]: print(f.split("/")[-1],pads(uplc.parse(open(f).read())))
