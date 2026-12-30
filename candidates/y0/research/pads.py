"""pads.py FILE..: filler bits before the data constant and at the end of the program."""
import sys; sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/lab'); sys.setrecursionlimit(9999)
import uplc
from pathlib import Path
real=uplc.bits; seen=[]
def bits(t,at=24):
    if t[0]=='con' and t[1]=='data': seen.append(8-(at+10)%8)
    return real(t,at)
uplc.bits=bits
g=real.__globals__; g['bits']=bits
for f in sys.argv[1:]:
    seen.clear(); n=bits(uplc.parse(Path(f).read_text())); print(f, 'pad before constant',seen[-1:], 'end pad',8-n%8, 'code bits without pads',n-24-sum(seen[-1:]))
