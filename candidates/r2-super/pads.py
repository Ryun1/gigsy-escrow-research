import sys; sys.path[:0]=['../../lab']
import uplc,cost
def pads(t):
    out=[]
    def b(t,at):
        k=t[0]
        if k=='con' and t[1]=='bytes': out.append((at+10)//8*8+8-(at+10)); return uplc.bits(t,at)
        if k=='var' or k in('builtin','error','con'): return uplc.bits(t,at)
        if k in('lam','force','delay'): return b(t[1],at+4)
        if k=='app': return b(t[2],b(t[1],at+4))
        at=b(t[1],at+4) if k=='case' else at+4+8
        for x in t[2]: at=b(x,at+1)
        return at+1
    e=b(t,24); return out,e
for f in sys.argv[1:]: print(f,pads(cost.load(f)))
