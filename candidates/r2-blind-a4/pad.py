import sys; sys.path[:0]=["lab"]
import uplc
def pad(t):
    pos=[]
    def go(t,at):
        k=t[0]
        if k in("lam","force","delay"): return go(t[1],at+4)
        if k=="app": return go(t[2],go(t[1],at+4))
        if k in("case","constr"):
            at=go(t[1],at+4) if k=="case" else at+12
            for b in t[2]: at=go(b,at+1)
            return at+1
        e=uplc.bits(t,at)
        if k=="con" and t[1]=="data": pos.append(8-(at+10)%8)
        return e
    return go(t,24),pos
if __name__=="__main__":
    for f in sys.argv[1:]: print(f,pad(uplc.parse(open(f).read())))
