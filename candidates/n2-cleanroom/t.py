import sys; sys.path.insert(0,'lab')
import uplc, ctx
def load(f):
    s=open(f).read(); ts=uplc.tokens(s); st=[]; out=[]
    for i,x in enumerate(ts):
        if x in '([': st.append(')' if x=='(' else ']')
        elif x in ')]':
            if x==']':
                while st and st[-1]==')': out.append(st.pop())
            assert st and st[-1]==x,('mismatch',' '.join(ts[max(0,i-12):i+3])); st.pop()
        out.append(x)
        if not st: break
    return ' '.join(out+st[::-1])
def price(src, prof=False):
    t=uplc.parse(src); b=uplc.bits(t); p={} ; tot=0; r=[]
    for a in ctx.AWARDS:
        try:
            v,m,c,s=uplc.evaluate(t,a,p); ok=v==('unit',()); r.append(ok)
            tot+=m*.0577+c*.0000721
        except uplc.Fail: r.append(None)
    rr=[]
    for a in ctx.REFUNDS:
        try: rr.append(uplc.evaluate(t,a)[0]==('unit',()))
        except uplc.Fail: rr.append(None)
    return b, uplc.size(t), tot/12, uplc.size(t)*44+tot/12, r, rr, p
if __name__=='__main__':
    for f in sys.argv[1:]:
        b,s,run,pr,r,rr,p=price(load(f))
        print(f,b,'bits',s,'bytes run %.0f total %.0f fine %.0f'%(run,pr,b*5.5+run),r if not all(r) else 'ok',rr if not all(rr) else 'ok')
        print({k:round(v/12) for k,v in sorted(p.items(),key=lambda q:-q[1])})
