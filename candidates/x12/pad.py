import sys; sys.path.insert(0,"lab"); import uplc
def pads(f):
    t=uplc.parse(open(f).read()); out=[]
    def go(t,at):
        k=t[0]
        if k=="con" and t[1]=="data": out.append((t[2],((at+10)//8+1)*8-(at+10)))
        if k=="var": return at+4+uplc.varint(t[1]+1)
        if k in("lam","force","delay"): return go(t[1],at+4)
        if k=="app": return go(t[2],go(t[1],at+4))
        if k in("case","constr"):
            at=go(t[1],at+4) if k=="case" else at+4+uplc.varint(t[1])
            for b in t[2]: at=go(b,at+1)
            return at+1
        return uplc.bits(t,at)
    e=go(t,24); return e,out
for f in sys.argv[1:]: print(f,pads(f))
