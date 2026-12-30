import sys; sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/lab')
import uplc
def pre(t,at):  # raw bits without padding, and pad used
    k=t[0]
    if k=='con' and t[1]=='data':
        e=uplc.bits(t,at); n=len(t[2])//2; pads.append(e-at-10-16-8*n)
        return e
    if k in('lam','force','delay'): return pre(t[1],at+4)
    if k=='app': return pre(t[2],pre(t[1],at+4))
    if k in('case','constr'):
        at=pre(t[1],at+4) if k=='case' else at+4+uplc.varint(t[1])
        for b in t[2]: at=pre(b,at+1)
        return at+1
    return uplc.bits(t,at)
for f in sys.argv[1:]:
    pads=[]; e=pre(uplc.parse(open(f).read()),24); print(f.split('/')[-1],'bits',e,'pads',pads,'raw',e-sum(pads))
