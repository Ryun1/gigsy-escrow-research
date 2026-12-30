from sweep2 import *; from pad import pads
def pay(vals):
    r=do(vals)
    if not r or r[0]=='FAIL': return None
    t=db(named(uplc.parse(r[3]))); ps,_=pads(t); b=uplc.bits(t); p=b-sum(ps)
    ideal=p+1+6   # best possible first pad, fixed second pad
    return (award(ideal,r[0][2]),r[0][0],ideal,b,ps,r[0][2],r[1],r[2])
if __name__=="__main__":
    with mp.get_context("fork").Pool(4) as P_: rows=[r for r in P_.imap_unordered(pay,itertools.product(*OPT.values()),chunksize=16) if r]
    rows.sort(key=lambda r:r[0])
    for r in rows[:12]: print(*r)
