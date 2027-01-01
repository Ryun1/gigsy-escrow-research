"""pad.py FILE..: bits, spare bits in the last byte, and the padding each empty bytestring takes"""
import sys; sys.path[:0]=["/Users/xxxx/auto-research/gigsy-escrow-research/lab","/Users/xxxx/auto-research/gigsy-escrow-research/lab/r2"]
import engine, uplc
for f in sys.argv[1:]:
    t=uplc.parse(open(f).read()); b=uplc.bits(t); L=[]
    def g(t,at):
        k=t[0]
        if k=="con" and t[1]=="bytes": L.append((at+10)//8*8+8-(at+10))
        if k in("lam","force","delay"): return g(t[1],at+4)
        if k=="app": return g(t[2],g(t[1],at+4))
        if k=="case":
            at=g(t[1],at+4)
            for x in t[2]: at=g(x,at+1)
            return at+1
        return uplc.bits(t,at)
    g(t,24); print(f,b,"bytes",b//8+1,"spare",7-b%8,"pads",L)
