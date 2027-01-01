"""p.py: pieces of d6b and two-a, and a pricer; P(src) gives bits, run, price, and run on each path"""
import sys; R='/Users/xxxx/auto-research/gigsy-escrow-research/'
sys.path[:0]=[R+'candidates/c3/x-c05188/fractions']
import price as f, uplc, engine
C=f.scored('escrow')
def P(s,name='',save=None):
    r=f.price(s,C); each=[f.price(s,[c]) for c in C]
    if r is None: b=uplc.bits(uplc.parse(s)); print(f'{name:24} REFUSES scored, {b} bits'); 
    else: print(f'{name:24} {r[0]} bits run {r[1]:.1f} ({each[0][1]:.1f}/{each[1][1]:.1f}) price {r[2]:.2f}   need {"WIN" if r[2]<10173.005 else round(r[2]-10173,1)}')
    if save: open(save,'w').write(s+'\n')
    return r
d6b=open(R+'candidates/c3/x-c05188/e-pairs/d6b.src').read().strip()
twoa=open(R+'candidates/c3/x-c05188/e-tag/two-a.src').read().strip()
twob=open(R+'candidates/c3/x-c05188/e-tag/two-b.src').read().strip()
live=open(R+'candidates/c3/escrow/best-10174.src').read().strip()
def sub(s,*prs):
    for a,b in prs:
        assert a in s,a; s=s.replace(a,b)
    return s
