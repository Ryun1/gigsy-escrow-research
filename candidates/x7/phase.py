"""padding in front of the data constant: phase.py FILE.."""
import sys; sys.path[:0]=["../../lab"]
import uplc
def pads(t):
    out=[]
    def w(t,at):
        k=t[0]
        if k=="con" and t[1]=="data": a=at+10; out.append((a//8+1)*8-a)
        if k=="lam" or k in("force","delay"): return w(t[1],at+4)
        if k=="app": return w(t[2],w(t[1],at+4))
        if k in("case","constr"):
            at=w(t[1],at+4) if k=="case" else at+4+uplc.varint(t[1])
            for b in t[2]: at=w(b,at+1)
            return at+1
        return uplc.bits(t,at)
    e=w(t,24); return e,out
if __name__=="__main__":
    for f in sys.argv[1:]: print(f,*pads(uplc.parse(open(f).read())))
