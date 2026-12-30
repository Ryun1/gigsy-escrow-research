import sys; from g import *
def pad(s):
    r=[]
    def f(t,at):
        k=t[0]
        if k in('lam','force','delay'): return f(t[1],at+4)
        if k=='app': return f(t[2],f(t[1],at+4))
        if k in('case','constr'):
            at=f(t[1],at+4) if k=='case' else at+4+uplc.varint(t[1])
            for b in t[2]: at=f(b,at+1)
            return at+1
        if k=='con' and t[1]=='data': r.append(8-(at+10)%8)
        return uplc.bits(t,at)
    f(uplc.parse(s),24); return r
if __name__=='__main__':
    for n in sys.argv[1:]: print(n,pad((D/f'{n}.src').read_text()))
