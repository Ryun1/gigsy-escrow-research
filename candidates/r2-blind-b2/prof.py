"""prof.py FILE: bits and executed cost per piece, for golfing"""
import sys; from pathlib import Path
R=Path('/Users/xxxx/auto-research/gigsy-escrow-research'); sys.path[:0]=[str(R/'lab/r2'),str(R/'lab')]
import uplc
t=uplc.parse(open(sys.argv[1]).read())
from collections import Counter
c=Counter()
def go(t):
    k=t[0]; c[t[1] if k=='builtin' else k]+=1
    if k in('lam','force','delay'): go(t[1])
    elif k=='app': go(t[1]); go(t[2])
    elif k in('case','constr'):
        if k=='case': go(t[1])
        for b in t[2]: go(b)
go(t); print(uplc.bits(t), dict(c.most_common()))
def find(t,at):
    k=t[0]
    if k=='con' and t[1]=='data':
        a=at+10; print('data const pad',(a//8+1)*8-a); 
    if k in('lam','force','delay'): find(t[1],at+4)
    elif k=='app': find(t[1],at+4); find(t[2],uplc.bits(t[1],at+4))
    elif k in('case','constr'):
        at=at+4
        if k=='case': find(t[1],at); at=uplc.bits(t[1],at)
        else: at+=8
        for b in t[2]: find(b,at+1); at=uplc.bits(b,at+1)
find(t,24)
