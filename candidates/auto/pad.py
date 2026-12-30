import sys; from core import *
def pads(t,at=24):
    """[pad bits] of each bytestring constant, and trailing"""
    out_=[]
    def go(t,at):
        k=t[0]
        if k=="con" and t[1]=="bytes":
            a=at+10; b=(a//8+1)*8; out_.append(b-a); return b+8
        if k in("lam","force","delay"): return go(t[1],at+4)
        if k=="app": return go(t[2],go(t[1],at+4))
        if k in("case","constr"):
            at=go(t[1],at+4) if k=="case" else at+12
            for b in t[2]: at=go(b,at+1)
            return at+1
        return uplc.bits(t,at)
    e=go(t,at); return out_,8-e%8
if __name__=="__main__":
  for f in sys.argv[1:]:
      t=db(named(cost.load(f))); print(f,uplc.bits(t),*pads(t))
